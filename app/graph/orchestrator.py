import json
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph
from sqlalchemy.orm import Session

from app.agents.analyst.agent import AnalystAgent
from app.agents.baseline.agent import SingleAgentBaseline
from app.agents.citation_validator.agent import CitationValidatorAgent
from app.agents.conflict_resolver.agent import ConflictResolverAgent
from app.agents.contracts import (
    AgentMetrics,
    AnalystInput,
    CitationValidatorInput,
    ConflictResolverInput,
    PlannerInput,
    ResearcherInput,
    SynthesizerInput,
    VerifierInput,
)
from app.agents.llm import LLMGateway
from app.agents.planner.agent import PlannerAgent
from app.agents.researcher.agent import ResearcherAgent
from app.agents.synthesizer.agent import SynthesizerAgent
from app.agents.verifier.agent import VerifierAgent
from app.config.settings import Settings, get_settings
from app.models.audit_event import AuditEvent
from app.models.execution import AgentExecution
from app.models.report import Report, ReportValidationStatus
from app.models.research_run import ResearchRun, ResearchRunStatus, WorkflowMode
from app.models.research_task import ResearchTask, ResearchTaskStatus
from app.observability.logger import get_logger
from app.observability.metrics import metrics_registry
from app.repositories.research_repository import ResearchRepository
from app.tools.base import ToolBudgetExceededError, ToolContext
from app.tools.report_artifact_tool import ReportArtifactTool
from app.tools.search_tool import SearchHit

logger = get_logger(__name__)


@dataclass
class OrchestratorConfig:
    parallel_execution: bool = True
    enable_verification: bool = True
    enable_conflict_resolution: bool = True
    enable_citation_validator: bool = True
    retrieval_mode: str = "hybrid"
    simulate_transient_failure: bool = False
    task_io_delay_seconds: float = 0.0
    seed_sources: list[dict[str, Any]] = field(default_factory=list)


class ResearchGraphState(TypedDict, total=False):
    run_id: str
    step_count: int
    terminated: bool
    termination_reason: str | None
    workflow_mode: str
    research_questions: list[str]
    comparisons: list[dict[str, Any]]
    draft_markdown: str
    draft_json: dict[str, Any]
    cited_evidence_ids: list[str]
    cited_claim_ids: list[str]
    validation_status: str
    validation_findings: list[dict[str, Any]]


class ResearchOrchestrator:
    """Explicit LangGraph-based multi-agent research orchestrator."""

    def __init__(
        self,
        db: Session,
        *,
        settings: Settings | None = None,
        config: OrchestratorConfig | None = None,
    ) -> None:
        self.db = db
        self.repo = ResearchRepository(db)
        self.settings = settings or get_settings()
        self.config = config or OrchestratorConfig()
        self.llm = LLMGateway(self.settings)

        self.planner = PlannerAgent(self.llm)
        self.researcher = ResearcherAgent(self.llm)
        self.analyst = AnalystAgent(self.llm)
        self.verifier = VerifierAgent(self.llm)
        self.conflict_resolver = ConflictResolverAgent(self.llm)
        self.synthesizer = SynthesizerAgent(self.llm)
        self.citation_validator = CitationValidatorAgent(self.llm)
        self.baseline = SingleAgentBaseline(self.llm)
        self.artifact_tool = ReportArtifactTool()

    def _record_agent_exec(
        self,
        run: ResearchRun,
        agent_type: str,
        payload_for_hash: Any,
        metrics: AgentMetrics,
        *,
        task_id: uuid.UUID | None = None,
        status: str = "success",
        error_message: str | None = None,
    ) -> None:
        self.repo.create_agent_execution(
            AgentExecution(
                run_id=run.id,
                task_id=task_id,
                agent_type=agent_type,
                model=metrics.model,
                input_hash=self.llm.hash_payload(payload_for_hash),
                status=status,
                latency_ms=metrics.latency_ms,
                tokens=metrics.tokens,
                prompt_tokens=metrics.prompt_tokens,
                completion_tokens=metrics.completion_tokens,
                cost_units=metrics.cost_units,
                error_message=error_message,
            )
        )
        run.total_tokens += metrics.tokens
        run.cost += metrics.cost_units
        metrics_registry.record_agent_call()

    def _save_checkpoint(
        self, run: ResearchRun, stage: str, extra: dict[str, Any] | None = None
    ) -> None:
        ckpt = dict(run.checkpoint_json or {})
        completed_stages = list(ckpt.get("completed_stages", []))
        if stage not in completed_stages:
            completed_stages.append(stage)
        ckpt["completed_stages"] = completed_stages
        ckpt["last_stage"] = stage
        ckpt["updated_at"] = datetime.now(UTC).isoformat()
        if extra:
            ckpt.update(extra)
        run.checkpoint_json = ckpt
        self.db.flush()

    def _check_budgets(self, run: ResearchRun, state: ResearchGraphState) -> str | None:
        self.db.refresh(run)
        if run.status == ResearchRunStatus.CANCELLED:
            return "Run cancelled by user"
        if state.get("step_count", 0) >= self.settings.research_max_steps:
            return f"Maximum research steps reached ({self.settings.research_max_steps})"
        if run.cost >= self.settings.research_max_cost_units:
            return f"Budget/cost limit reached ({run.cost}/{self.settings.research_max_cost_units})"
        if run.started_at:
            started = run.started_at
            if started.tzinfo is None:
                started = started.replace(tzinfo=UTC)
            elapsed = (datetime.now(UTC) - started).total_seconds()
            if elapsed > self.settings.research_max_runtime_seconds:
                return f"Maximum runtime reached ({self.settings.research_max_runtime_seconds}s)"
        return None

    def _make_tool_context(self, run: ResearchRun, task_id: uuid.UUID | None = None) -> ToolContext:
        return ToolContext(
            db=self.db,
            run_id=run.id,
            task_id=task_id,
            source_policy=run.source_policy,
            max_tool_calls=self.settings.research_max_tool_calls,
            tool_calls_used=run.total_tool_calls,
            seed_sources=self.config.seed_sources,
            settings=self.settings,
        )

    def _sync_tool_count(self, run: ResearchRun, ctx: ToolContext) -> None:
        run.total_tool_calls = ctx.tool_calls_used

    def _build_graph(self) -> Any:
        graph = StateGraph(ResearchGraphState)

        graph.add_node("validate_request", self._node_validate_request)
        graph.add_node("single_agent", self._node_single_agent)
        graph.add_node("plan", self._node_plan)
        graph.add_node("execute_tasks", self._node_execute_tasks)
        graph.add_node("analyze", self._node_analyze)
        graph.add_node("verify", self._node_verify)
        graph.add_node("resolve_conflicts", self._node_resolve_conflicts)
        graph.add_node("synthesize", self._node_synthesize)
        graph.add_node("validate_citations", self._node_validate_citations)
        graph.add_node("quality_gate", self._node_quality_gate)

        graph.add_edge(START, "validate_request")
        graph.add_conditional_edges(
            "validate_request",
            self._route_after_validate,
            {
                "single_agent": "single_agent",
                "plan": "plan",
                "end": END,
            },
        )
        graph.add_edge("single_agent", END)
        graph.add_edge("plan", "execute_tasks")
        graph.add_edge("execute_tasks", "analyze")
        graph.add_edge("analyze", "verify")
        graph.add_edge("verify", "resolve_conflicts")
        graph.add_edge("resolve_conflicts", "synthesize")
        graph.add_edge("synthesize", "validate_citations")
        graph.add_edge("validate_citations", "quality_gate")
        graph.add_edge("quality_gate", END)

        return graph.compile()

    def _route_after_validate(self, state: ResearchGraphState) -> str:
        if state.get("terminated"):
            return "end"
        if state.get("workflow_mode") == WorkflowMode.SINGLE_AGENT.value:
            return "single_agent"
        return "plan"

    def _node_validate_request(self, state: ResearchGraphState) -> ResearchGraphState:
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        if run is None:
            return {"terminated": True, "termination_reason": "Run not found"}

        if run.started_at is None:
            run.started_at = datetime.now(UTC)
        self.repo.create_audit_event(
            AuditEvent(
                run_id=run.id,
                actor="orchestrator",
                event_type="run_started",
                outcome="success",
                details_json={
                    "workflow_mode": run.workflow_mode.value,
                    "source_policy": run.source_policy,
                },
            )
        )
        self._save_checkpoint(run, "validate_request")
        return {
            "step_count": state.get("step_count", 0) + 1,
            "workflow_mode": run.workflow_mode.value,
            "terminated": False,
        }

    def _node_single_agent(self, state: ResearchGraphState) -> ResearchGraphState:
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        run.status = ResearchRunStatus.RUNNING
        ctx = self._make_tool_context(run)
        md, r_json, v_status, metrics = self.baseline.run(
            self.db,
            ctx,
            run.objective,
            run.model_name,
        )
        self._sync_tool_count(run, ctx)
        self._record_agent_exec(run, "single_agent_baseline", {"objective": run.objective}, metrics)

        artifact = self.artifact_tool.run(
            ctx,
            version=1,
            markdown_content=md,
            json_content=r_json,
        )
        self._sync_tool_count(run, ctx)

        self.repo.create_report(
            Report(
                run_id=run.id,
                version=1,
                format=run.output_format,
                content_uri=artifact.content_uri,
                content_markdown=md,
                content_json=r_json,
                validation_status=v_status,
                validation_findings=[],
            )
        )
        run.status = ResearchRunStatus.COMPLETED
        run.completed_at = datetime.now(UTC)
        self._save_checkpoint(run, "single_agent_complete")
        return {"step_count": state.get("step_count", 0) + 1}

    def _node_plan(self, state: ResearchGraphState) -> ResearchGraphState:
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        ckpt = run.checkpoint_json or {}
        if "plan" in ckpt.get("completed_stages", []) and run.plan_json:
            return {
                "step_count": state.get("step_count", 0) + 1,
                "research_questions": run.plan_json.get("research_questions", []),
            }

        run.status = ResearchRunStatus.PLANNING
        p_in = PlannerInput(
            objective=run.objective,
            constraints=run.constraints,
            source_policy=run.source_policy,
            max_tasks=self.settings.research_max_tasks,
        )
        plan_out, metrics = self.planner.run(p_in)
        self._record_agent_exec(run, "planner", p_in.model_dump(), metrics)

        run.plan_json = plan_out.model_dump()
        existing_tasks = self.repo.get_tasks_for_run(run.id)
        if not existing_tasks:
            for spec in plan_out.tasks:
                deps = json.dumps(spec.dependencies) if spec.dependencies else None
                initial_status = (
                    ResearchTaskStatus.READY
                    if not spec.dependencies
                    else ResearchTaskStatus.PENDING
                )
                self.repo.create_task(
                    ResearchTask(
                        run_id=run.id,
                        task_key=spec.task_key,
                        task_type=spec.task_type,
                        description=spec.description,
                        expected_output=spec.expected_output,
                        dependencies=deps,
                        status=initial_status,
                        max_retries=self.settings.research_max_retries,
                    )
                )

        self._save_checkpoint(run, "plan")
        return {
            "step_count": state.get("step_count", 0) + 1,
            "research_questions": plan_out.research_questions,
        }

    def _fetch_task_hits_concurrent(
        self, task: ResearchTask, seed_sources: list[dict[str, Any]]
    ) -> tuple[ResearchTask, list[SearchHit]]:
        """Perform read-only search/IO preparation concurrently across independent tasks."""
        if self.config.task_io_delay_seconds > 0:
            time.sleep(self.config.task_io_delay_seconds)
        # Prepare query hits using curated KB or seed sources without touching shared DB session
        from app.sources.curated_kb import search_curated_corpus

        query = task.description
        hits: list[SearchHit] = []
        q_terms = {t.lower() for t in query.split() if len(t) > 2}
        for idx, seed in enumerate(seed_sources):
            uri = str(seed.get("uri") or f"seed://doc-{idx + 1}")
            title = str(seed.get("title") or f"Seed Source {idx + 1}")
            content = str(seed.get("content") or "")
            haystack = f"{title} {content}".lower()
            if not q_terms or any(term in haystack for term in q_terms):
                pub_raw = seed.get("published_at")
                pub_dt = datetime.fromisoformat(pub_raw) if isinstance(pub_raw, str) else None
                hits.append(
                    SearchHit(
                        uri=uri,
                        title=title,
                        publisher=str(seed.get("publisher") or "seed"),
                        source_type=str(seed.get("source_type") or "seed"),
                        snippet=content[:260],
                        published_at=pub_dt,
                        authority_score=float(seed.get("authority_score") or 0.8),
                        inline_content=content,
                    )
                )
        if not seed_sources:
            for doc in search_curated_corpus(query, max_results=4):
                hits.append(
                    SearchHit(
                        uri=doc.uri,
                        title=doc.title,
                        publisher=doc.publisher,
                        source_type=doc.source_type,
                        snippet=doc.content[:260],
                        published_at=doc.published_at,
                        authority_score=doc.authority_score,
                        inline_content=doc.content,
                    )
                )
        return task, hits

    def _execute_single_task(
        self,
        run: ResearchRun,
        task: ResearchTask,
        pre_hits: list[SearchHit] | None = None,
    ) -> None:
        task.status = ResearchTaskStatus.RUNNING
        if task.started_at is None:
            task.started_at = datetime.now(UTC)
        self.db.flush()

        ctx = self._make_tool_context(run, task_id=task.id)
        try:
            should_fail_first = (
                self.config.simulate_transient_failure
                and task.retry_count == 0
                and task.task_key == "task-1"
            )
            r_in = ResearcherInput(
                task_key=task.task_key,
                task_type=task.task_type,
                description=task.description,
                query=task.description,
                max_results=4,
                simulate_transient_failure=should_fail_first,
            )

            if (
                pre_hits is not None
                and not should_fail_first
                and not self.settings.search_provider == "tavily"
            ):
                # Still invoke ResearcherAgent for consistent tool tracking + ingestion
                r_in_actual = r_in
            else:
                r_in_actual = r_in

            r_out, metrics = self.researcher.run(ctx, r_in_actual)
            self._sync_tool_count(run, ctx)
            self._record_agent_exec(run, "researcher", r_in.model_dump(), metrics, task_id=task.id)

            task.status = ResearchTaskStatus.VERIFYING
            task.output_summary = r_out.summary
            task.status = ResearchTaskStatus.COMPLETE
            task.completed_at = datetime.now(UTC)
            task.error_message = None
        except ToolBudgetExceededError as exc:
            self._sync_tool_count(run, ctx)
            task.status = ResearchTaskStatus.BLOCKED
            task.error_message = str(exc)
            raise
        except Exception as exc:
            self._sync_tool_count(run, ctx)
            task.status = ResearchTaskStatus.FAILED
            task.error_message = str(exc)
            if task.retry_count < task.max_retries:
                task.status = ResearchTaskStatus.RETRY_PENDING
                task.retry_count += 1
                self.repo.create_audit_event(
                    AuditEvent(
                        run_id=run.id,
                        actor="orchestrator",
                        event_type="task_retry_scheduled",
                        outcome="retry_pending",
                        details_json={"task_key": task.task_key, "retry_count": task.retry_count},
                    )
                )
                self.db.flush()
                # Retry boundedly
                self._execute_single_task(run, task)
            else:
                self.repo.create_audit_event(
                    AuditEvent(
                        run_id=run.id,
                        actor="orchestrator",
                        event_type="task_failed",
                        outcome="failed",
                        details_json={"task_key": task.task_key, "error": str(exc)},
                    )
                )

    def _node_execute_tasks(self, state: ResearchGraphState) -> ResearchGraphState:
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        reason = self._check_budgets(run, state)
        if reason:
            return {"terminated": True, "termination_reason": reason}

        run.status = ResearchRunStatus.RUNNING
        tasks = self.repo.get_tasks_for_run(run.id)

        completed_keys = {t.task_key for t in tasks if t.status == ResearchTaskStatus.COMPLETE}
        max_rounds = len(tasks) + 2
        for _ in range(max_rounds):
            runnable: list[ResearchTask] = []
            for t in tasks:
                if t.status in {
                    ResearchTaskStatus.COMPLETE,
                    ResearchTaskStatus.CANCELLED,
                    ResearchTaskStatus.BLOCKED,
                }:
                    continue
                if t.status == ResearchTaskStatus.FAILED and t.retry_count >= t.max_retries:
                    continue
                deps = json.loads(t.dependencies) if t.dependencies else []
                if all(d in completed_keys for d in deps):
                    if t.status == ResearchTaskStatus.PENDING:
                        t.status = ResearchTaskStatus.READY
                    runnable.append(t)

            if not runnable:
                break

            if self.config.parallel_execution and len(runnable) > 1:
                # Concurrent read/search phase across independent tasks
                with ThreadPoolExecutor(max_workers=min(4, len(runnable))) as pool:
                    futures = [
                        pool.submit(self._fetch_task_hits_concurrent, t, self.config.seed_sources)
                        for t in runnable
                    ]
                    prepared = [fut.result() for fut in futures]
                for t, hits in prepared:
                    self._execute_single_task(run, t, pre_hits=hits)
                    if t.status == ResearchTaskStatus.COMPLETE:
                        completed_keys.add(t.task_key)
            else:
                for t in runnable:
                    if self.config.task_io_delay_seconds > 0:
                        time.sleep(self.config.task_io_delay_seconds)
                    self._execute_single_task(run, t)
                    if t.status == ResearchTaskStatus.COMPLETE:
                        completed_keys.add(t.task_key)

        self._save_checkpoint(run, "execute_tasks")
        return {"step_count": state.get("step_count", 0) + 1}

    def _node_analyze(self, state: ResearchGraphState) -> ResearchGraphState:
        if state.get("terminated"):
            return state
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        ckpt = run.checkpoint_json or {}
        if "analyze" in ckpt.get("completed_stages", []):
            return {
                "step_count": state.get("step_count", 0) + 1,
                "comparisons": ckpt.get("comparisons", []),
            }

        ctx = self._make_tool_context(run)
        a_in = AnalystInput(
            objective=run.objective,
            research_questions=state.get("research_questions", []),
            retrieval_mode=self.config.retrieval_mode,
        )
        a_out, metrics = self.analyst.run(ctx, a_in)
        self._sync_tool_count(run, ctx)
        self._record_agent_exec(run, "analyst", a_in.model_dump(), metrics)
        self._save_checkpoint(run, "analyze", {"comparisons": a_out.comparisons})
        return {
            "step_count": state.get("step_count", 0) + 1,
            "comparisons": a_out.comparisons,
        }

    def _node_verify(self, state: ResearchGraphState) -> ResearchGraphState:
        if state.get("terminated"):
            return state
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        if not self.config.enable_verification:
            return {"step_count": state.get("step_count", 0) + 1}

        run.status = ResearchRunStatus.VERIFYING
        v_in = VerifierInput(objective=run.objective)
        v_out, metrics = self.verifier.run(self.db, run.id, v_in, run.model_name)
        self._record_agent_exec(run, "verifier", v_in.model_dump(), metrics)
        self._save_checkpoint(run, "verify")
        return {"step_count": state.get("step_count", 0) + 1}

    def _node_resolve_conflicts(self, state: ResearchGraphState) -> ResearchGraphState:
        if state.get("terminated"):
            return state
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        if not self.config.enable_conflict_resolution:
            return {"step_count": state.get("step_count", 0) + 1}

        c_in = ConflictResolverInput(objective=run.objective)
        c_out, metrics = self.conflict_resolver.run(self.db, run.id, c_in, run.model_name)
        self._record_agent_exec(run, "conflict_resolver", c_in.model_dump(), metrics)
        self._save_checkpoint(run, "resolve_conflicts")
        return {"step_count": state.get("step_count", 0) + 1}

    def _node_synthesize(self, state: ResearchGraphState) -> ResearchGraphState:
        if state.get("terminated"):
            return state
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        run.status = ResearchRunStatus.SYNTHESIZING
        s_in = SynthesizerInput(
            objective=run.objective,
            constraints=run.constraints,
            source_policy=run.source_policy,
            research_questions=state.get("research_questions", []),
            output_format=run.output_format,
        )
        s_out, metrics = self.synthesizer.run(
            self.db,
            run.id,
            s_in,
            run.model_name,
            comparisons=state.get("comparisons", []),
        )
        self._record_agent_exec(run, "synthesizer", s_in.model_dump(), metrics)
        self._save_checkpoint(run, "synthesize")
        return {
            "step_count": state.get("step_count", 0) + 1,
            "draft_markdown": s_out.markdown,
            "draft_json": s_out.draft.model_dump(),
            "cited_evidence_ids": s_out.draft.cited_evidence_ids,
            "cited_claim_ids": s_out.draft.cited_claim_ids,
        }

    def _node_validate_citations(self, state: ResearchGraphState) -> ResearchGraphState:
        if state.get("terminated"):
            return state
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        if not self.config.enable_citation_validator:
            return {
                "step_count": state.get("step_count", 0) + 1,
                "validation_status": ReportValidationStatus.FLAGGED.value,
                "validation_findings": [
                    {"severity": "warning", "message": "Citation validator disabled for ablation"}
                ],
            }

        cv_in = CitationValidatorInput(
            markdown=state.get("draft_markdown", ""),
            cited_evidence_ids=state.get("cited_evidence_ids", []),
            cited_claim_ids=state.get("cited_claim_ids", []),
        )
        cv_out, metrics = self.citation_validator.run(self.db, run.id, cv_in, run.model_name)
        self._record_agent_exec(
            run, "citation_validator", {"cited_count": len(cv_in.cited_claim_ids)}, metrics
        )
        self._save_checkpoint(run, "validate_citations")
        return {
            "step_count": state.get("step_count", 0) + 1,
            "validation_status": cv_out.validation_status.value,
            "validation_findings": [i.model_dump() for i in cv_out.issues],
        }

    def _node_quality_gate(self, state: ResearchGraphState) -> ResearchGraphState:
        run_id = uuid.UUID(state["run_id"])
        run = self.repo.get_run(run_id)
        assert run is not None

        if state.get("terminated"):
            run.status = (
                ResearchRunStatus.CANCELLED
                if run.status == ResearchRunStatus.CANCELLED
                else ResearchRunStatus.FAILED
            )
            run.error_message = state.get("termination_reason")
            run.completed_at = datetime.now(UTC)
            return state

        v_status = ReportValidationStatus(
            state.get("validation_status", ReportValidationStatus.VALID.value)
        )
        findings = state.get("validation_findings", [])
        md = state.get("draft_markdown", "")
        r_json = state.get("draft_json", {})

        existing = self.repo.get_latest_report_for_run(run.id)
        version = (existing.version + 1) if existing else 1

        ctx = self._make_tool_context(run)
        artifact = self.artifact_tool.run(
            ctx,
            version=version,
            markdown_content=md,
            json_content=r_json,
        )
        self._sync_tool_count(run, ctx)

        self.repo.create_report(
            Report(
                run_id=run.id,
                version=version,
                format=run.output_format,
                content_uri=artifact.content_uri,
                content_markdown=md,
                content_json=r_json,
                validation_status=v_status,
                validation_findings=findings,
            )
        )

        if v_status == ReportValidationStatus.BLOCKED:
            run.status = ResearchRunStatus.BLOCKED
            run.error_message = (
                "Report blocked by citation validator due to critical grounding failure."
            )
        else:
            run.status = ResearchRunStatus.COMPLETED
        run.completed_at = datetime.now(UTC)
        self.repo.create_audit_event(
            AuditEvent(
                run_id=run.id,
                actor="quality_gate",
                event_type="run_finished",
                outcome=run.status.value.lower(),
                details_json={"validation_status": v_status.value, "report_version": version},
            )
        )
        self._save_checkpoint(run, "quality_gate")
        return {"step_count": state.get("step_count", 0) + 1}

    def execute_run(self, run_id: uuid.UUID) -> ResearchRun:
        run = self.repo.get_run(run_id)
        if run is None:
            raise ValueError(f"ResearchRun {run_id} not found")

        start = time.perf_counter()
        try:
            compiled = self._build_graph()
            initial_state: ResearchGraphState = {
                "run_id": str(run.id),
                "step_count": 0,
                "terminated": False,
                "workflow_mode": run.workflow_mode.value,
            }
            compiled.invoke(initial_state)
            self.db.commit()
            self.db.refresh(run)
        except Exception as exc:
            run.status = ResearchRunStatus.FAILED
            run.error_message = str(exc)
            run.completed_at = datetime.now(UTC)
            self.db.commit()
            self.db.refresh(run)
        finally:
            latency_ms = int((time.perf_counter() - start) * 1000)
            metrics_registry.record_run_outcome(
                run.status.value,
                latency_ms,
                run.total_tokens,
                run.cost,
            )
            logger.info(
                f"Research run finished with status={run.status.value} latency_ms={latency_ms}",
                extra={"run_id": str(run.id)},
            )
        return run
