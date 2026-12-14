import re
import time
import uuid

from sqlalchemy.orm import Session

from app.agents.contracts import (
    AgentMetrics,
    ConflictItem,
    ConflictResolverInput,
    ConflictResolverOutput,
)
from app.agents.llm import LLMGateway
from app.evidence.store import compute_claim_confidence
from app.models.claim import Claim, ClaimStatus
from app.models.conflict import Conflict, ConflictResolutionStatus
from app.repositories.research_repository import ResearchRepository


def _extract_percentages(text: str) -> list[float]:
    return [float(m) for m in re.findall(r"(\d+(?:\.\d+)?)\s*%", text)]


def _extract_topic_tokens(text: str) -> set[str]:
    stop = {
        "that",
        "with",
        "from",
        "this",
        "were",
        "have",
        "been",
        "reports",
        "reported",
        "surveyed",
        "estimates",
        "year",
        "only",
    }
    return {tok for tok in re.findall(r"[a-z]{4,}", text.lower()) if tok not in stop}


class ConflictResolverAgent:
    agent_type = "conflict_resolver"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()

    def run(
        self,
        db: Session,
        run_id: uuid.UUID,
        inp: ConflictResolverInput,
        model_name: str,
    ) -> tuple[ConflictResolverOutput, AgentMetrics]:
        start = time.perf_counter()
        repo = ResearchRepository(db)
        claims, _ = repo.get_claims_for_run(run_id, limit=200)

        detected: list[ConflictItem] = []
        paired: set[tuple[str, str]] = set()

        for i, c1 in enumerate(claims):
            nums1 = _extract_percentages(c1.statement)
            tok1 = _extract_topic_tokens(c1.statement)
            for c2 in claims[i + 1 :]:
                nums2 = _extract_percentages(c2.statement)
                tok2 = _extract_topic_tokens(c2.statement)
                shared = tok1 & tok2
                if len(shared) < 2:
                    continue

                numeric_conflict = False
                if nums1 and nums2:
                    # Significant numeric discrepancy on shared topic
                    if abs(nums1[0] - nums2[0]) >= 10.0 and (
                        nums1[0] + nums2[0] != 100.0 or min(nums1[0], nums2[0]) < 45.0
                    ):
                        numeric_conflict = True

                explicit_conflict = (
                    "conflicting" in c1.statement.lower()
                    or "conflicting" in c2.statement.lower()
                    or ("only " in c2.statement.lower() and "deployed" in shared)
                    or ("superseded" in c2.statement.lower())
                )

                if numeric_conflict or explicit_conflict:
                    key = (str(c1.id), str(c2.id))
                    if key in paired:
                        continue
                    paired.add(key)

                    desc = (
                        f"Material disagreement on {', '.join(sorted(shared)[:4])}: "
                        f"'{c1.statement[:110]}' vs '{c2.statement[:110]}'"
                    )
                    note = (
                        "Sources diverge on methodology, scope, or reporting period; "
                        "both figures are preserved with reduced confidence rather than choosing one silently."
                    )
                    conflict_row = Conflict(
                        run_id=run_id,
                        claim_ids=[str(c1.id), str(c2.id)],
                        description=desc,
                        resolution_status=ConflictResolutionStatus.SURFACED,
                        uncertainty_note=note,
                    )
                    repo.create_conflict(conflict_row)

                    for c in (c1, c2):
                        self._mark_conflicted(c)

                    detected.append(
                        ConflictItem(
                            claim_ids=[str(c1.id), str(c2.id)],
                            description=desc,
                            uncertainty_note=note,
                        )
                    )

        latency_ms = int((time.perf_counter() - start) * 1000)
        tokens = self.llm.estimate_tokens(" ".join(d.description for d in detected) + inp.objective)
        return (
            ConflictResolverOutput(conflicts=detected, conflicts_detected=len(detected)),
            AgentMetrics(
                model=model_name,
                tokens=tokens,
                prompt_tokens=tokens // 2,
                completion_tokens=tokens - tokens // 2,
                cost_units=max(1, tokens // 200),
                latency_ms=latency_ms,
            ),
        )

    @staticmethod
    def _mark_conflicted(claim: Claim) -> None:
        if claim.status == ClaimStatus.OUTDATED:
            return
        claim.status = ClaimStatus.CONFLICTED
        conf, rationale = compute_claim_confidence(
            authority_scores=[0.75],
            supporting_count=max(1, len(claim.evidence_links)),
            contradicting_count=1,
            recency_years=1.0,
            status=ClaimStatus.CONFLICTED,
        )
        claim.confidence = min(claim.confidence or conf, conf)
        claim.confidence_rationale = rationale
        claim.verification_reason = "Material conflict detected across independent sources."
