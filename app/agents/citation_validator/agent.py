import re
import time
import uuid

from sqlalchemy.orm import Session

from app.agents.contracts import (
    AgentMetrics,
    CitationValidatorInput,
    CitationValidatorOutput,
    ValidationIssue,
)
from app.agents.llm import LLMGateway
from app.models.claim import ClaimStatus
from app.models.report import ReportValidationStatus
from app.repositories.research_repository import ResearchRepository


class CitationValidatorAgent:
    agent_type = "citation_validator"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()

    def run(
        self,
        db: Session,
        run_id: uuid.UUID,
        inp: CitationValidatorInput,
        model_name: str,
    ) -> tuple[CitationValidatorOutput, AgentMetrics]:
        start = time.perf_counter()
        repo = ResearchRepository(db)

        ev_items, _ = repo.get_evidence_for_run(run_id, limit=500)
        valid_ev_ids = {str(ev.id) for ev in ev_items}
        claims, _ = repo.get_claims_for_run(run_id, limit=200)
        claim_map = {str(c.id): c for c in claims}

        issues: list[ValidationIssue] = []

        # 1. Verify every [ev:<id>] tag in markdown points to real stored evidence in this run
        found_tags = re.findall(r"\[ev:([0-9a-fA-F-]{36})\]", inp.markdown)
        valid_tag_count = 0
        for tag_id in found_tags:
            if tag_id in valid_ev_ids:
                valid_tag_count += 1
            else:
                issues.append(
                    ValidationIssue(
                        severity="critical",
                        message=f"Fabricated or cross-run citation ID detected: {tag_id}",
                    )
                )

        # 2. Verify every cited claim actually has stored ClaimEvidence links
        cited_with_evidence = 0
        for cid in inp.cited_claim_ids:
            claim = claim_map.get(cid)
            if claim is None:
                issues.append(
                    ValidationIssue(
                        severity="critical",
                        message=f"Cited claim ID {cid} does not exist in run state",
                        claim_id=cid,
                    )
                )
                continue
            linked_valid = [
                str(lnk.evidence_id)
                for lnk in claim.evidence_links
                if str(lnk.evidence_id) in valid_ev_ids
            ]
            if linked_valid:
                cited_with_evidence += 1
            else:
                issues.append(
                    ValidationIssue(
                        severity="critical",
                        message=f"Important claim lacks valid supporting evidence link: {claim.statement[:80]}",
                        claim_id=cid,
                    )
                )

        # 3. Check for high-importance unsupported claims
        for claim in claims:
            if claim.status == ClaimStatus.UNSUPPORTED and claim.importance >= 2:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        message=f"Unsupported claim excluded from synthesis: {claim.statement[:80]}",
                        claim_id=str(claim.id),
                    )
                )
            elif claim.status == ClaimStatus.CONFLICTED:
                issues.append(
                    ValidationIssue(
                        severity="info",
                        message=f"Conflicted claim surfaced with uncertainty: {claim.statement[:80]}",
                        claim_id=str(claim.id),
                    )
                )

        correctness = (valid_tag_count / len(found_tags)) if found_tags else 1.0
        completeness = (
            (cited_with_evidence / len(inp.cited_claim_ids)) if inp.cited_claim_ids else 1.0
        )

        has_critical = any(i.severity == "critical" for i in issues)
        has_warning = any(i.severity == "warning" for i in issues)

        if has_critical:
            status = ReportValidationStatus.BLOCKED
        elif has_warning or any(c.status == ClaimStatus.CONFLICTED for c in claims):
            status = ReportValidationStatus.FLAGGED
        else:
            status = ReportValidationStatus.VALID

        latency_ms = int((time.perf_counter() - start) * 1000)
        tokens = self.llm.estimate_tokens(inp.markdown[:1000])
        return (
            CitationValidatorOutput(
                validation_status=status,
                issues=issues,
                citation_correctness_rate=round(correctness, 4),
                citation_completeness_rate=round(completeness, 4),
            ),
            AgentMetrics(
                model=model_name,
                tokens=tokens,
                prompt_tokens=tokens,
                completion_tokens=64,
                cost_units=1,
                latency_ms=latency_ms,
            ),
        )
