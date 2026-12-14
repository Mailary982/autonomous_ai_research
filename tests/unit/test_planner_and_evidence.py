from sqlalchemy.orm import Session

from app.agents.contracts import PlannerInput
from app.agents.planner.agent import PlannerAgent
from app.evidence.store import EvidenceStore, compute_claim_confidence
from app.models.claim import ClaimStatus
from app.models.research_run import ResearchRun
from app.repositories.research_repository import ResearchRepository
from app.tools.base import ToolContext
from app.tools.calculator_tool import CalculatorTool
from app.tools.structured_data_tool import StructuredDataTool


def test_planner_decomposes_comparison_into_parallel_tasks() -> None:
    planner = PlannerAgent()
    out, metrics = planner.run(
        PlannerInput(objective="Compare LangGraph and CrewAI for enterprise adoption")
    )
    assert len(out.tasks) >= 2
    assert all(t.dependencies == [] for t in out.tasks[:2])
    assert len(out.research_questions) >= 2
    assert metrics.tokens > 0


def test_evidence_store_deduplication_and_hybrid_search(db_session: Session) -> None:
    repo = ResearchRepository(db_session)
    run = repo.create_run(ResearchRun(objective="Test deduplication and hybrid search"))
    db_session.commit()

    store = EvidenceStore(db_session)
    content = "pgvector combines HNSW vector cosine similarity with lexical BM25 matching."
    s1, ev1, dedup1, _ = store.ingest_source(
        run_id=run.id,
        task_id=None,
        uri="https://example.org/a",
        raw_content=content,
        title="Doc A",
    )
    s2, ev2, dedup2, _ = store.ingest_source(
        run_id=run.id,
        task_id=None,
        uri="https://mirror.org/b",
        raw_content=content,
        title="Doc B",
    )
    assert dedup1 is False
    assert dedup2 is True
    assert s1.id == s2.id
    assert len(ev1) == len(ev2)

    hits = store.search_evidence(run_id=run.id, query="vector cosine matching", mode="hybrid")
    assert len(hits) == 1
    assert hits[0][1] > 0.1


def test_deterministic_confidence_formula() -> None:
    high, rationale = compute_claim_confidence(
        authority_scores=[0.92, 0.88],
        supporting_count=2,
        contradicting_count=0,
        recency_years=0.5,
        status=ClaimStatus.SUPPORTED,
    )
    conflicted, _ = compute_claim_confidence(
        authority_scores=[0.80],
        supporting_count=1,
        contradicting_count=1,
        recency_years=0.5,
        status=ClaimStatus.CONFLICTED,
    )
    unsupported, _ = compute_claim_confidence(
        authority_scores=[],
        supporting_count=0,
        contradicting_count=0,
        recency_years=None,
        status=ClaimStatus.UNSUPPORTED,
    )
    assert high > conflicted > unsupported
    assert "authority=" in rationale


def test_calculator_and_structured_data_tools(db_session: Session) -> None:
    repo = ResearchRepository(db_session)
    run = repo.create_run(ResearchRun(objective="Tool verification test"))
    db_session.commit()

    ctx = ToolContext(db=db_session, run_id=run.id)
    calc = CalculatorTool().run(ctx, "((1240 - 980) / 980) * 100")
    assert round(calc.value, 2) == 26.53

    sd = StructuredDataTool().run(
        ctx,
        dataset="ai_orchestration_platforms",
        filter_key="platform",
        filter_value="LangGraph",
    )
    assert len(sd.rows) == 1
    assert sd.rows[0]["checkpointing"] is True
