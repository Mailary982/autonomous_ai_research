import time
import uuid
from typing import Any

from sqlalchemy.orm import Session

from app.agents.contracts import (
    AgentMetrics,
    DraftReport,
    SynthesizerInput,
    SynthesizerOutput,
)
from app.agents.llm import LLMGateway
from app.models.claim import ClaimStatus
from app.repositories.research_repository import ResearchRepository


class SynthesizerAgent:
    agent_type = "synthesizer"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()

    def run(
        self,
        db: Session,
        run_id: uuid.UUID,
        inp: SynthesizerInput,
        model_name: str,
        comparisons: list[dict[str, Any]] | None = None,
    ) -> tuple[SynthesizerOutput, AgentMetrics]:
        start = time.perf_counter()
        repo = ResearchRepository(db)

        claims, _ = repo.get_claims_for_run(run_id, limit=200)
        sources = repo.get_sources_for_run(run_id)
        ev_items, _ = repo.get_evidence_for_run(run_id, limit=500)
        conflicts = repo.get_conflicts_for_run(run_id)
        tasks = repo.get_tasks_for_run(run_id)

        ev_by_id = {str(ev.id): ev for ev in ev_items}
        cited_evidence_ids: list[str] = []
        cited_claim_ids: list[str] = []

        key_findings: list[dict[str, Any]] = []
        analysis_paragraphs: list[str] = []
        risks: list[str] = []
        uncertainties: list[str] = []
        open_gaps: list[str] = []

        usable_claims = [c for c in claims if c.status != ClaimStatus.UNSUPPORTED]
        unsupported_claims = [c for c in claims if c.status == ClaimStatus.UNSUPPORTED]

        if not sources or not usable_claims:
            exec_summary = (
                f"Insufficient verified evidence was found to answer '{inp.objective}' with confidence. "
                "The system intentionally withholds unsupported assertions and surfaces this gap."
            )
            open_gaps.append(
                "No authoritative evidence records matched the research objective under the active source policy."
            )
        else:
            supported_count = sum(1 for c in usable_claims if c.status == ClaimStatus.SUPPORTED)
            conflicted_count = sum(1 for c in usable_claims if c.status == ClaimStatus.CONFLICTED)
            exec_summary = (
                f"Investigation of '{inp.objective}' completed across {len(tasks)} research tasks, "
                f"ingesting {len(sources)} unique sources and {len(ev_items)} evidence excerpts. "
                f"Of {len(claims)} extracted claims, {supported_count} are fully SUPPORTED"
                + (f" and {conflicted_count} are CONFLICTED." if conflicted_count else ".")
            )

        for claim in usable_claims:
            ev_ids = [
                str(lnk.evidence_id)
                for lnk in claim.evidence_links
                if str(lnk.evidence_id) in ev_by_id
            ]
            cited_claim_ids.append(str(claim.id))
            for eid in ev_ids:
                if eid not in cited_evidence_ids:
                    cited_evidence_ids.append(eid)

            citation_tags = " ".join(f"[ev:{eid}]" for eid in ev_ids)
            key_findings.append(
                {
                    "claim_id": str(claim.id),
                    "statement": claim.statement,
                    "status": claim.status.value,
                    "confidence": claim.confidence,
                    "evidence_ids": ev_ids,
                }
            )
            analysis_paragraphs.append(
                f"- **{claim.status.value}** (confidence {claim.confidence:.2f}): "
                f"{claim.statement} {citation_tags}".strip()
            )
            if (
                "risk" in claim.statement.lower()
                or "concentration" in claim.statement.lower()
                or "injection" in claim.statement.lower()
            ):
                risks.append(f"{claim.statement} {citation_tags}".strip())
            if claim.status == ClaimStatus.OUTDATED:
                uncertainties.append(
                    f"Outdated source warning for claim '{claim.statement[:90]}': {claim.verification_reason}"
                )

        for conf in conflicts:
            uncertainties.append(f"{conf.description} — {conf.uncertainty_note or ''}".strip())

        if unsupported_claims:
            open_gaps.append(
                f"{len(unsupported_claims)} candidate claim(s) lacked supporting evidence and were excluded from verified findings."
            )
        if not risks:
            risks.append(
                "Standard model, source freshness, and external data availability limitations apply."
            )
        if not open_gaps:
            open_gaps.append("No critical evidence gaps detected within the configured task scope.")

        source_entries = [
            {
                "source_id": str(s.id),
                "title": s.title,
                "uri": s.uri,
                "publisher": s.publisher,
                "source_type": s.source_type,
                "authority_score": s.authority_score,
                "published_at": s.published_at.isoformat() if s.published_at else None,
                "retrieved_at": s.retrieved_at.isoformat(),
                "content_hash": s.content_hash,
            }
            for s in sources
        ]

        recommendations = [
            "Review any CONFLICTED or OUTDATED claims in the Evidence Explorer before making high-stakes decisions.",
            "Re-run targeted follow-up tasks if additional primary filings or real-time feeds are added to the allowlist.",
        ]

        draft = DraftReport(
            executive_summary=exec_summary,
            research_question_and_scope=(
                f"Objective: {inp.objective}\n"
                f"Constraints: {inp.constraints or 'None specified'}\n"
                "Sub-questions:\n" + "\n".join(f"- {q}" for q in inp.research_questions)
            ),
            methodology_and_source_policy=(
                f"Source policy: `{inp.source_policy}`. External content was sanitized against prompt injection, "
                "deduplicated via SHA-256 content hashes, verified against stored evidence locators, "
                "and checked by the Citation Validator."
            ),
            key_findings=key_findings,
            evidence_backed_analysis="\n".join(analysis_paragraphs)
            if analysis_paragraphs
            else "No verified evidence-backed findings available.",
            comparisons_matrix=comparisons or [],
            risks_and_counterarguments=risks,
            conflicting_evidence_and_uncertainty=uncertainties
            if uncertainties
            else ["No material source conflicts detected."],
            recommendations=recommendations,
            open_questions_and_gaps=open_gaps,
            sources=source_entries,
            cited_evidence_ids=cited_evidence_ids,
            cited_claim_ids=cited_claim_ids,
        )

        markdown = self._render_markdown(draft)
        latency_ms = int((time.perf_counter() - start) * 1000)
        tokens = self.llm.estimate_tokens(markdown)
        return (
            SynthesizerOutput(draft=draft, markdown=markdown),
            AgentMetrics(
                model=model_name,
                tokens=tokens,
                prompt_tokens=tokens // 2,
                completion_tokens=tokens - tokens // 2,
                cost_units=max(1, tokens // 180),
                latency_ms=latency_ms,
            ),
        )

    @staticmethod
    def _render_markdown(draft: DraftReport) -> str:
        lines: list[str] = [
            "# Autonomous Research Decision Report",
            "",
            "## 1. Executive Summary",
            draft.executive_summary,
            "",
            "## 2. Research Question & Scope",
            draft.research_question_and_scope,
            "",
            "## 3. Methodology / Source Policy",
            draft.methodology_and_source_policy,
            "",
            "## 4. Key Findings",
        ]
        if draft.key_findings:
            for item in draft.key_findings:
                ev_tags = " ".join(f"[ev:{eid}]" for eid in item["evidence_ids"])
                lines.append(
                    f"- **[{item['status']} | conf={item['confidence']:.2f}]** "
                    f"{item['statement']} {ev_tags}".strip()
                )
        else:
            lines.append("- No verified findings met grounding criteria.")

        lines.extend(
            [
                "",
                "## 5. Evidence-backed Analysis",
                draft.evidence_backed_analysis,
                "",
                "## 6. Comparisons / Decision Matrix",
            ]
        )
        if draft.comparisons_matrix:
            for row in draft.comparisons_matrix:
                lines.append(f"- {row}")
        else:
            lines.append("- See Key Findings for qualitative and quantitative comparisons.")

        lines.extend(
            [
                "",
                "## 7. Risks & Counterarguments",
                *[f"- {r}" for r in draft.risks_and_counterarguments],
                "",
                "## 8. Conflicting Evidence / Uncertainty",
                *[f"- {u}" for u in draft.conflicting_evidence_and_uncertainty],
                "",
                "## 9. Recommendations or Decision Considerations",
                *[f"- {rec}" for rec in draft.recommendations],
                "",
                "## 10. Open Questions / Evidence Gaps",
                *[f"- {gap}" for gap in draft.open_questions_and_gaps],
                "",
                "## 11. Sources",
            ]
        )
        if draft.sources:
            for src in draft.sources:
                lines.append(
                    f"- **{src['title']}** ({src['publisher']}, auth={src['authority_score']}) — `{src['uri']}`"
                )
        else:
            lines.append("- No sources ingested.")

        return "\n".join(lines)
