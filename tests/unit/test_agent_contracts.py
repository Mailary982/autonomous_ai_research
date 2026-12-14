import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.agents.citation_validator.agent import CitationValidatorAgent
from app.agents.conflict_resolver.agent import ConflictResolverAgent
from app.agents.contracts import (
    CitationValidatorInput,
    ConflictResolverInput,
    VerifierInput,
)
from app.agents.verifier.agent import VerifierAgent
from app.evidence.store import EvidenceStore
from app.models.claim import Claim, ClaimEvidence, ClaimEvidenceRelationship, ClaimStatus
from app.models.report import ReportValidationStatus
from app.models.research_run import ResearchRun
from app.repositories.research_repository import ResearchRepository


def test_verifier_flags_unsupported_and_outdated_claims(db_session: Session) -> None:
    repo = ResearchRepository(db_session)
    run = repo.create_run(ResearchRun(objective="Verify latest FY2026 company revenue"))
    db_session.commit()

    store = EvidenceStore(db_session)
    _, ev_old, _, _ = store.ingest_source(
        run_id=run.id,
        task_id=None,
        uri="https://archive.example.org/2021",
        raw_content="Company revenue was 300 million in 2021.",
        published_at=datetime(2021, 1, 1, tzinfo=UTC),
        authority_override=0.80,
    )

    c_unsup = repo.create_claim(Claim(run_id=run.id, statement="Unverified claim", importance=3))
    c_old = repo.create_claim(Claim(run_id=run.id, statement="2021 revenue was 300M", importance=2))
    repo.create_claim_evidence(
        ClaimEvidence(
            claim_id=c_old.id,
            evidence_id=ev_old[0].id,
            relationship_type=ClaimEvidenceRelationship.SUPPORTS,
        )
    )
    db_session.commit()

    out, _ = VerifierAgent().run(
        db_session,
        run.id,
        VerifierInput(objective=run.objective),
        "test-model",
    )
    statuses = {v.claim_id: v.status for v in out.verified_claims}
    assert statuses[str(c_unsup.id)] == ClaimStatus.UNSUPPORTED
    assert statuses[str(c_old.id)] == ClaimStatus.OUTDATED


def test_conflict_resolver_surfaces_disagreement(db_session: Session) -> None:
    repo = ResearchRepository(db_session)
    run = repo.create_run(ResearchRun(objective="Enterprise AI adoption conflict check"))
    db_session.commit()

    c1 = repo.create_claim(
        Claim(
            run_id=run.id,
            statement="Analyst A reports 68% of enterprises deployed production agentic workflows.",
            status=ClaimStatus.SUPPORTED,
            confidence=0.82,
        )
    )
    c2 = repo.create_claim(
        Claim(
            run_id=run.id,
            statement="Analyst B reports only 31% of enterprises deployed production agentic workflows.",
            status=ClaimStatus.SUPPORTED,
            confidence=0.82,
        )
    )
    db_session.commit()

    out, _ = ConflictResolverAgent().run(
        db_session,
        run.id,
        ConflictResolverInput(objective=run.objective),
        "test-model",
    )
    assert out.conflicts_detected >= 1
    assert c1.status == ClaimStatus.CONFLICTED
    assert c2.status == ClaimStatus.CONFLICTED


def test_citation_validator_blocks_fabricated_evidence_id(db_session: Session) -> None:
    repo = ResearchRepository(db_session)
    run = repo.create_run(ResearchRun(objective="Citation validation test"))
    db_session.commit()

    fake_ev_id = str(uuid.uuid4())
    out, _ = CitationValidatorAgent().run(
        db_session,
        run.id,
        CitationValidatorInput(
            markdown=f"Claim supported by [ev:{fake_ev_id}]",
            cited_evidence_ids=[fake_ev_id],
            cited_claim_ids=[],
        ),
        "test-model",
    )
    assert out.validation_status == ReportValidationStatus.BLOCKED
    assert out.citation_correctness_rate == 0.0
