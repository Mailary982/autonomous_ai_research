import re
from typing import Any

from app.agents.contracts import AgentMetrics, PlannerInput, PlannerOutput, PlannerTaskSpec
from app.agents.llm import LLMGateway


class PlannerAgent:
    agent_type = "planner"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()

    def _build_deterministic_plan(self, inp: PlannerInput) -> dict[str, Any]:
        obj = inp.objective.strip()
        lower = obj.lower()

        tasks: list[dict[str, Any]] = []
        questions: list[str] = []
        risk_flags: list[str] = []

        # Detect comparison objectives ("compare X and Y" / "X vs Y")
        compare_match = re.search(
            r"compare\s+([A-Za-z0-9_.\- ]+?)\s+(?:and|vs\.?|versus)\s+([A-Za-z0-9_.\- ]+?)(?:\s+for|\s+in|$)",
            obj,
            flags=re.IGNORECASE,
        )
        if compare_match:
            subj_a = compare_match.group(1).strip()
            subj_b = compare_match.group(2).strip()
            questions = [
                f"What are the capabilities, architecture, and strengths of {subj_a}?",
                f"What are the capabilities, architecture, and strengths of {subj_b}?",
                f"What risks, limitations, or conflicting findings exist when comparing {subj_a} and {subj_b}?",
            ]
            tasks = [
                {
                    "task_key": "task-1",
                    "task_type": "research",
                    "description": f"Research {subj_a} capabilities, architecture, and benchmarks",
                    "expected_output": f"Sources and evidence excerpts for {subj_a}",
                    "dependencies": [],
                },
                {
                    "task_key": "task-2",
                    "task_type": "research",
                    "description": f"Research {subj_b} capabilities, architecture, and benchmarks",
                    "expected_output": f"Sources and evidence excerpts for {subj_b}",
                    "dependencies": [],
                },
                {
                    "task_key": "task-3",
                    "task_type": "risk_research",
                    "description": f"Gather enterprise governance, trade-offs, and risks for {subj_a} vs {subj_b}",
                    "expected_output": "Risk and limitation evidence",
                    "dependencies": [],
                },
            ]
        else:
            questions = [
                f"What verified evidence addresses the primary objective: {obj}?",
                "What quantitative metrics, benchmarks, or primary filings support these findings?",
                "What risks, limitations, outdated data, or conflicting sources affect the conclusion?",
            ]
            # Split into independent parallel domain tasks bounded by max_tasks
            tasks = [
                {
                    "task_key": "task-1",
                    "task_type": "research",
                    "description": f"Primary source discovery and evidence collection for: {obj}",
                    "expected_output": "Primary sources and supporting passages",
                    "dependencies": [],
                },
                {
                    "task_key": "task-2",
                    "task_type": "verification_research",
                    "description": f"Independent corroboration, recent benchmarks, and risk/conflict search for: {obj}",
                    "expected_output": "Corroborating or contradicting evidence",
                    "dependencies": [],
                },
            ]
            if len(obj) > 90 or "due diligence" in lower or "company" in lower or "market" in lower:
                tasks.append(
                    {
                        "task_key": "task-3",
                        "task_type": "structured_analysis",
                        "description": f"Query structured metrics and historical context for: {obj}",
                        "expected_output": "Structured facts and recency check",
                        "dependencies": [],
                    }
                )

        if "latest" in lower or "2026" in lower or "recent" in lower or "current" in lower:
            risk_flags.append("time_sensitive_topic")
        if "conflict" in lower or "market" in lower or "adoption" in lower:
            risk_flags.append("potential_source_disagreement")
        if inp.constraints:
            risk_flags.append("user_constraints_applied")

        tasks = tasks[: max(1, inp.max_tasks)]
        deps = {t["task_key"]: list(t["dependencies"]) for t in tasks}

        return {
            "research_goal": obj,
            "assumptions": [
                f"Source policy enforced: {inp.source_policy}",
                "All retrieved external content is treated as untrusted data.",
                "Important claims require stored provenance links before synthesis.",
            ],
            "research_questions": questions,
            "tasks": tasks,
            "dependencies": deps,
            "source_policy": inp.source_policy,
            "completion_criteria": [
                "All planned research tasks reach terminal state.",
                "Important claims are verified and linked to evidence IDs.",
                "Material conflicts and evidence gaps are surfaced explicitly.",
            ],
            "risk_flags": risk_flags,
        }

    def run(self, inp: PlannerInput) -> tuple[PlannerOutput, AgentMetrics]:
        fallback = self._build_deterministic_plan(inp)
        payload, meta = self.llm.complete_json(
            system_prompt=(
                "You are the Planner Agent. Output structured JSON matching PlannerOutput "
                "with research_goal, assumptions, research_questions, tasks, dependencies, "
                "source_policy, completion_criteria, and risk_flags."
            ),
            user_prompt=f"Objective: {inp.objective}\nConstraints: {inp.constraints}\nPolicy: {inp.source_policy}",
            fallback_payload=fallback,
            fast=True,
        )
        # Ensure typed task specs validate cleanly even if LLM returns partial fields
        raw_tasks = payload.get("tasks") or fallback["tasks"]
        parsed_tasks = [PlannerTaskSpec.model_validate(t) for t in raw_tasks[: inp.max_tasks]]
        output = PlannerOutput(
            research_goal=str(payload.get("research_goal") or inp.objective),
            assumptions=list(payload.get("assumptions") or fallback["assumptions"]),
            research_questions=list(
                payload.get("research_questions") or fallback["research_questions"]
            ),
            tasks=parsed_tasks,
            dependencies=dict(payload.get("dependencies") or fallback["dependencies"]),
            source_policy=str(payload.get("source_policy") or inp.source_policy),
            completion_criteria=list(
                payload.get("completion_criteria") or fallback["completion_criteria"]
            ),
            risk_flags=list(payload.get("risk_flags") or fallback["risk_flags"]),
        )
        metrics = AgentMetrics(
            model=str(meta["model"]),
            tokens=int(meta["tokens"]),
            prompt_tokens=int(meta["prompt_tokens"]),
            completion_tokens=int(meta["completion_tokens"]),
            cost_units=int(meta["cost_units"]),
            latency_ms=int(meta["latency_ms"]),
        )
        return output, metrics
