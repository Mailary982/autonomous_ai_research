import time
import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.agents.contracts import (
    AgentMetrics,
    VerifiedClaimResult,
    VerifierInput,
    VerifierOutput,
)
from app.agents.llm import LLMGateway
from app.evidence.store import compute_claim_confidence
from app.models.claim import ClaimEvidenceRelationship, ClaimStatus
from app.repositories.research_repository import ResearchRepository


class VerifierAgent:
    agent_type = "verifier"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()

    def run(
        self,
        db: Session,
        run_id: uuid.UUID,
        inp: VerifierInput,
        model_name: str,
    ) -> tuple[VerifierOutput, AgentMetrics]:
        start = time.perf_counter()
        repo = ResearchRepository(db)
        claims, _ = repo.get_claims_for_run(run_id, limit=200)
        ev_items, _ = repo.get_evidence_for_run(run_id, limit=500)
        ev_map = {str(ev.id): ev for ev in ev_items}

        now = datetime.now(UTC)
        obj_lower = inp.objective.lower()
        time_sensitive = any(
            kw in obj_lower for kw in ("latest", "current", "recent", "2026", "fy2026", "today")
        )

        verified_results: list[VerifiedClaimResult] = []
        sup_cnt = 0
        unsup_cnt = 0
        outdated_cnt = 0

        for claim in claims:
            supporting_links = [
                lnk
                for lnk in claim.evidence_links
                if lnk.relationship_type == ClaimEvidenceRelationship.SUPPORTS
            ]
            contradicting_links = [
                lnk
                for lnk in claim.evidence_links
                if lnk.relationship_type == ClaimEvidenceRelationship.CONTRADICTS
            ]

            auth_scores: list[float] = []
            recencies: list[float] = []
            for lnk in supporting_links:
                ev = ev_map.get(str(lnk.evidence_id))
                if ev:
                    auth = ev.source.authority_score if ev.source else ev.quality_score
                    auth_scores.append(auth)
                    if ev.source and ev.source.published_at:
                        pub = ev.source.published_at
                        if pub.tzinfo is None:
                            pub = pub.replace(tzinfo=UTC)
                        age_years = max(0.0, (now - pub).days / 365.25)
                        recencies.append(age_years)

            min_recency = min(recencies) if recencies else None
            max_recency = max(recencies) if recencies else None

            if not supporting_links or not auth_scores:
                status = ClaimStatus.UNSUPPORTED
                reason = "No stored evidence records support this claim."
                unsup_cnt += 1
            elif contradicting_links:
                status = ClaimStatus.CONFLICTED
                reason = "Contradictory evidence links detected."
            elif time_sensitive and max_recency is not None and max_recency > 3.0:
                status = ClaimStatus.OUTDATED
                reason = (
                    f"Supporting source is {max_recency:.1f} years old on a time-sensitive query."
                )
                outdated_cnt += 1
            elif max(auth_scores) >= 0.70 and len(supporting_links) >= 1:
                status = ClaimStatus.SUPPORTED
                reason = "Verified against authoritative stored evidence."
                sup_cnt += 1
            else:
                status = ClaimStatus.PARTIALLY_SUPPORTED
                reason = "Supported by lower-authority or single non-primary source."

            conf, rationale = compute_claim_confidence(
                authority_scores=auth_scores,
                supporting_count=len(supporting_links),
                contradicting_count=len(contradicting_links),
                recency_years=min_recency,
                status=status,
            )

            claim.status = status
            claim.confidence = conf
            claim.confidence_rationale = rationale
            claim.verification_reason = reason

            verified_results.append(
                VerifiedClaimResult(
                    claim_id=str(claim.id),
                    statement=claim.statement,
                    status=status,
                    confidence=conf,
                    rationale=rationale,
                    reason=reason,
                )
            )

        latency_ms = int((time.perf_counter() - start) * 1000)
        tokens = self.llm.estimate_tokens(" ".join(r.statement for r in verified_results))
        return (
            VerifierOutput(
                verified_claims=verified_results,
                supported_count=sup_cnt,
                unsupported_count=unsup_cnt,
                outdated_count=outdated_cnt,
            ),
            AgentMetrics(
                model=model_name,
                tokens=tokens,
                prompt_tokens=tokens // 2,
                completion_tokens=tokens - tokens // 2,
                cost_units=max(1, tokens // 200),
                latency_ms=latency_ms,
            ),
        )
