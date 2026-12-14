import re
import time

from sqlalchemy.orm import Session

from app.agents.contracts import AgentMetrics
from app.agents.llm import LLMGateway
from app.models.claim import Claim, ClaimEvidence, ClaimEvidenceRelationship, ClaimStatus
from app.models.report import ReportValidationStatus
from app.repositories.research_repository import ResearchRepository
from app.tools.base import ToolContext
from app.tools.fetch_tool import FetchSourceInput, FetchSourceTool
from app.tools.search_tool import SearchTool


class SingleAgentBaseline:
    """Single-agent research baseline for Section 8.3 and 13.3 ablation comparisons.

    Executes a single linear search -> ingest -> draft pass without specialist planner,
    verifier, conflict resolver, or citation validator gates.
    """

    agent_type = "single_agent_baseline"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()
        self.search_tool = SearchTool()
        self.fetch_tool = FetchSourceTool()

    def run(
        self,
        db: Session,
        ctx: ToolContext,
        objective: str,
        model_name: str,
    ) -> tuple[str, dict[str, object], ReportValidationStatus, AgentMetrics]:
        start = time.perf_counter()
        repo = ResearchRepository(db)

        hits = self.search_tool.run(ctx, query=objective, max_results=3)
        for hit in hits:
            self.fetch_tool.run(
                ctx,
                FetchSourceInput(
                    uri=hit.uri,
                    title=hit.title,
                    publisher=hit.publisher,
                    source_type=hit.source_type,
                    published_at=hit.published_at,
                    authority_override=hit.authority_score,
                    inline_content=hit.inline_content,
                ),
            )

        ev_items, _ = repo.get_evidence_for_run(ctx.run_id, limit=20)
        findings: list[str] = []
        for ev in ev_items[:5]:
            sent = re.split(r"(?<=[.!?])\s+", ev.excerpt.strip())[0]
            claim = Claim(
                run_id=ctx.run_id,
                statement=sent,
                status=ClaimStatus.PARTIALLY_SUPPORTED,
                confidence=0.65,
                importance=2,
                created_by=self.agent_type,
            )
            repo.create_claim(claim)
            repo.create_claim_evidence(
                ClaimEvidence(
                    claim_id=claim.id,
                    evidence_id=ev.id,
                    relationship_type=ClaimEvidenceRelationship.SUPPORTS,
                )
            )
            findings.append(f"- {sent} [ev:{ev.id}]")

        sources = repo.get_sources_for_run(ctx.run_id)
        md = (
            "# Single-Agent Baseline Report\n\n"
            f"## Objective\n{objective}\n\n"
            "## Findings\n"
            + ("\n".join(findings) if findings else "- No evidence found.")
            + "\n\n## Sources\n"
            + ("\n".join(f"- {s.title} (`{s.uri}`)" for s in sources) if sources else "- None")
        )
        report_json: dict[str, object] = {
            "mode": "single_agent",
            "objective": objective,
            "findings": findings,
            "sources": [s.uri for s in sources],
        }
        latency_ms = int((time.perf_counter() - start) * 1000)
        tokens = self.llm.estimate_tokens(objective + md)
        return (
            md,
            report_json,
            ReportValidationStatus.FLAGGED,
            AgentMetrics(
                model=model_name,
                tokens=tokens,
                prompt_tokens=tokens // 2,
                completion_tokens=tokens - tokens // 2,
                cost_units=max(1, tokens // 200),
                latency_ms=latency_ms,
            ),
        )
