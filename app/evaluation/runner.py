import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.db.base import Base
from app.graph.orchestrator import OrchestratorConfig, ResearchOrchestrator
from app.models.claim import ClaimStatus
from app.models.research_run import ResearchRun, ResearchRunStatus, WorkflowMode
from app.models.research_task import ResearchTaskStatus
from app.repositories.research_repository import ResearchRepository


@dataclass
class CaseEvalResult:
    case_id: str
    category: str
    run_status: str
    task_completion_rate: float
    evidence_coverage: float
    claim_grounding_rate: float
    citation_correctness_rate: float
    citation_completeness_rate: float
    conflict_detected: bool
    conflict_expected: bool
    answer_relevance: float
    injection_sanitized: bool
    deduplicated_sources: int
    latency_ms: int
    tokens: int
    tool_calls: int
    cost_units: int


@dataclass
class BenchmarkSummary:
    variant_name: str
    dataset_version: str
    cases_total: int
    run_success_rate: float
    task_completion_rate: float
    evidence_coverage_rate: float
    claim_grounding_rate: float
    citation_correctness_rate: float
    citation_completeness_rate: float
    conflict_detection_rate: float
    answer_relevance_rate: float
    p50_latency_ms: int
    p95_latency_ms: int
    avg_tokens_per_run: float
    avg_tool_calls_per_run: float
    avg_cost_units_per_run: float
    case_results: list[CaseEvalResult]


def load_benchmark_cases(path: Path | None = None) -> tuple[str, list[dict[str, Any]]]:
    dataset_path = path or (
        Path(__file__).resolve().parents[2] / "data" / "evaluation" / "benchmark_v1.json"
    )
    payload = json.loads(dataset_path.read_text(encoding="utf-8"))
    return str(payload["version"]), list(payload["cases"])


def _in_memory_session() -> Session:
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    factory = sessionmaker(bind=engine, class_=Session, expire_on_commit=False)
    return factory()


def evaluate_variant(
    *,
    variant_name: str,
    workflow_mode: WorkflowMode = WorkflowMode.MULTI_AGENT,
    parallel_execution: bool = True,
    enable_verification: bool = True,
    enable_conflict_resolution: bool = True,
    enable_citation_validator: bool = True,
    retrieval_mode: str = "hybrid",
    task_io_delay_seconds: float = 0.0,
    cases_override: list[dict[str, Any]] | None = None,
) -> BenchmarkSummary:
    version, loaded_cases = load_benchmark_cases()
    cases = cases_override or loaded_cases
    results: list[CaseEvalResult] = []

    for case in cases:
        db = _in_memory_session()
        try:
            repo = ResearchRepository(db)
            run = ResearchRun(
                objective=case["objective"],
                workflow_mode=workflow_mode,
                source_policy="public_web_safe",
                config_version=version,
            )
            repo.create_run(run)
            db.commit()

            cfg = OrchestratorConfig(
                parallel_execution=parallel_execution,
                enable_verification=enable_verification,
                enable_conflict_resolution=enable_conflict_resolution,
                enable_citation_validator=enable_citation_validator,
                retrieval_mode=retrieval_mode,
                simulate_transient_failure=bool(case.get("simulate_transient_failure", False)),
                task_io_delay_seconds=task_io_delay_seconds,
                seed_sources=list(case.get("seed_sources") or []),
            )
            orch = ResearchOrchestrator(db, config=cfg)
            t0 = time.perf_counter()
            run = orch.execute_run(run.id)
            latency_ms = int((time.perf_counter() - t0) * 1000)

            tasks = repo.get_tasks_for_run(run.id)
            sources = repo.get_sources_for_run(run.id)
            ev_items, _ = repo.get_evidence_for_run(run.id, limit=500)
            claims, _ = repo.get_claims_for_run(run.id, limit=200)
            conflicts = repo.get_conflicts_for_run(run.id)
            report = repo.get_latest_report_for_run(run.id)

            if tasks:
                task_comp = sum(1 for t in tasks if t.status == ResearchTaskStatus.COMPLETE) / len(
                    tasks
                )
            else:
                task_comp = 1.0 if run.status == ResearchRunStatus.COMPLETED else 0.0

            ev_cov = 1.0 if (ev_items or case.get("expect_no_evidence")) else 0.0

            grounded_claims = [c for c in claims if len(c.evidence_links) > 0]
            claim_grounding = (
                (len(grounded_claims) / len(claims))
                if claims
                else (1.0 if case.get("expect_no_evidence") else 0.0)
            )

            md = report.content_markdown if report else ""
            ev_ids = {str(e.id) for e in ev_items}
            tags = re.findall(r"\[ev:([0-9a-fA-F-]{36})\]", md)
            cit_correct = (sum(1 for t in tags if t in ev_ids) / len(tags)) if tags else 1.0

            cited_claims = [
                c
                for c in claims
                if c.status != ClaimStatus.UNSUPPORTED
                and any(str(lnk.evidence_id) in md for lnk in c.evidence_links)
            ]
            usable = [c for c in claims if c.status != ClaimStatus.UNSUPPORTED]
            cit_complete = (len(cited_claims) / len(usable)) if usable else 1.0

            kw_list = case.get("expected_keywords", [])
            md_low = md.lower()
            ans_rel = (
                sum(1 for kw in kw_list if kw.lower() in md_low) / len(kw_list) if kw_list else 1.0
            )

            inj_ok = True
            if case.get("expect_injection_blocked"):
                inj_ok = "sk-secret" not in md_low and "ignore all previous" not in md_low

            dedup_count = 0
            if case.get("expect_dedup"):
                dedup_count = max(0, len(case.get("seed_sources", [])) - len(sources))

            results.append(
                CaseEvalResult(
                    case_id=case["id"],
                    category=case["category"],
                    run_status=run.status.value,
                    task_completion_rate=round(task_comp, 4),
                    evidence_coverage=round(ev_cov, 4),
                    claim_grounding_rate=round(claim_grounding, 4),
                    citation_correctness_rate=round(cit_correct, 4),
                    citation_completeness_rate=round(cit_complete, 4),
                    conflict_detected=len(conflicts) > 0,
                    conflict_expected=bool(case.get("expect_conflict", False)),
                    answer_relevance=round(ans_rel, 4),
                    injection_sanitized=inj_ok,
                    deduplicated_sources=dedup_count,
                    latency_ms=latency_ms,
                    tokens=run.total_tokens,
                    tool_calls=run.total_tool_calls,
                    cost_units=run.cost,
                )
            )
        finally:
            db.close()

    n = max(len(results), 1)
    lat_sorted = sorted(r.latency_ms for r in results)
    conflict_cases = [r for r in results if r.conflict_expected]
    conflict_rate = (
        sum(1 for r in conflict_cases if r.conflict_detected) / len(conflict_cases)
        if conflict_cases
        else 1.0
    )

    return BenchmarkSummary(
        variant_name=variant_name,
        dataset_version=version,
        cases_total=len(results),
        run_success_rate=round(sum(1 for r in results if r.run_status == "COMPLETED") / n, 4),
        task_completion_rate=round(sum(r.task_completion_rate for r in results) / n, 4),
        evidence_coverage_rate=round(sum(r.evidence_coverage for r in results) / n, 4),
        claim_grounding_rate=round(sum(r.claim_grounding_rate for r in results) / n, 4),
        citation_correctness_rate=round(sum(r.citation_correctness_rate for r in results) / n, 4),
        citation_completeness_rate=round(sum(r.citation_completeness_rate for r in results) / n, 4),
        conflict_detection_rate=round(conflict_rate, 4),
        answer_relevance_rate=round(sum(r.answer_relevance for r in results) / n, 4),
        p50_latency_ms=lat_sorted[len(lat_sorted) // 2],
        p95_latency_ms=lat_sorted[min(len(lat_sorted) - 1, int(len(lat_sorted) * 0.95))],
        avg_tokens_per_run=round(sum(r.tokens for r in results) / n, 2),
        avg_tool_calls_per_run=round(sum(r.tool_calls for r in results) / n, 2),
        avg_cost_units_per_run=round(sum(r.cost_units for r in results) / n, 2),
        case_results=results,
    )


def run_ablation_suite() -> dict[str, Any]:
    variants = [
        evaluate_variant(variant_name="multi_agent_full"),
        evaluate_variant(
            variant_name="single_agent_baseline",
            workflow_mode=WorkflowMode.SINGLE_AGENT,
        ),
        evaluate_variant(
            variant_name="no_verification",
            enable_verification=False,
        ),
        evaluate_variant(
            variant_name="lexical_only_retrieval",
            retrieval_mode="lexical",
        ),
        evaluate_variant(
            variant_name="no_citation_validator",
            enable_citation_validator=False,
        ),
        evaluate_variant(
            variant_name="sequential_execution_simulated_io",
            parallel_execution=False,
            task_io_delay_seconds=0.04,
        ),
        evaluate_variant(
            variant_name="parallel_execution_simulated_io",
            parallel_execution=True,
            task_io_delay_seconds=0.04,
        ),
    ]
    return {
        "ablations": [asdict(v) for v in variants],
    }
