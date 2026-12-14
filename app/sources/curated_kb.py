from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass(frozen=True)
class CuratedDocument:
    uri: str
    title: str
    publisher: str
    source_type: str
    published_at: datetime
    authority_score: float
    tags: tuple[str, ...]
    content: str


CURATED_CORPUS: tuple[CuratedDocument, ...] = (
    CuratedDocument(
        uri="kb://langgraph-architecture-2026",
        title="LangGraph Stateful Multi-Agent Orchestration Reference",
        publisher="LangChain Engineering Docs",
        source_type="official_docs",
        published_at=datetime(2026, 3, 15, tzinfo=UTC),
        authority_score=0.90,
        tags=(
            "langgraph",
            "orchestration",
            "multi-agent",
            "ai",
            "platform",
            "workflow",
            "checkpoint",
        ),
        content=(
            "LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, "
            "conditional edges, and durable checkpointing.\n\n"
            "Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and "
            "human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis.\n\n"
            "Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability "
            "for node latency, token usage, and failure recovery."
        ),
    ),
    CuratedDocument(
        uri="kb://crewai-framework-overview-2026",
        title="CrewAI Role-Based Multi-Agent Framework Evaluation",
        publisher="Enterprise AI Engineering Review",
        source_type="technical_report",
        published_at=datetime(2026, 2, 10, tzinfo=UTC),
        authority_score=0.78,
        tags=("crewai", "multi-agent", "ai", "platform", "orchestration", "comparison"),
        content=(
            "CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation.\n\n"
            "CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph "
            "state control than explicit state-machine orchestrators like LangGraph.\n\n"
            "For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, "
            "engineers frequently prefer explicit DAG or state-graph orchestration."
        ),
    ),
    CuratedDocument(
        uri="kb://pgvector-hybrid-retrieval-2026",
        title="PostgreSQL pgvector Hybrid Search Best Practices",
        publisher="PostgreSQL Global Development Group",
        source_type="official_docs",
        published_at=datetime(2026, 4, 2, tzinfo=UTC),
        authority_score=0.92,
        tags=("pgvector", "postgresql", "vector", "hybrid", "retrieval", "semantic", "bm25", "rag"),
        content=(
            "Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, "
            "product names, and numeric claims compared to dense embeddings alone.\n\n"
            "Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables "
            "traceable claim-to-evidence provenance.\n\n"
            "Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap."
        ),
    ),
    CuratedDocument(
        uri="kb://ai-market-adoption-report-a-2026",
        title="Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A)",
        publisher="Northstar Tech Research",
        source_type="market_research",
        published_at=datetime(2026, 5, 20, tzinfo=UTC),
        authority_score=0.76,
        tags=("enterprise", "ai", "market", "adoption", "growth", "cloud", "forecast", "platform"),
        content=(
            "Northstar Tech Research reports that 68% of surveyed Fortune 1000 enterprises deployed at least one production "
            "agentic AI workflow by Q2 2026.\n\n"
            "Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, "
            "driven by customer support automation and internal research copilots."
        ),
    ),
    CuratedDocument(
        uri="kb://ai-market-adoption-report-b-2026",
        title="Enterprise GenAI Governance & ROI Audit 2026 (Analyst Firm B)",
        publisher="Meridian Risk Institute",
        source_type="market_research",
        published_at=datetime(2026, 6, 1, tzinfo=UTC),
        authority_score=0.80,
        tags=("enterprise", "ai", "market", "adoption", "risk", "conflict", "governance", "growth"),
        content=(
            "Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment "
            "of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination "
            "and auditability concerns.\n\n"
            "Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting "
            "with higher analyst estimates because many firms deferred production rollouts."
        ),
    ),
    CuratedDocument(
        uri="kb://acme-corp-10k-2026",
        title="Acme Cloud Corp FY2026 Annual Filing & Risk Summary",
        publisher="SEC EDGAR Filings",
        source_type="regulatory_filing",
        published_at=datetime(2026, 3, 28, tzinfo=UTC),
        authority_score=0.95,
        tags=("company", "acme", "financials", "revenue", "competitors", "risks", "due diligence"),
        content=(
            "Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, "
            "representing 26.5% year-over-year growth with a gross margin of 74%.\n\n"
            "Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference "
            "costs, and intense competition from hyperscale cloud providers.\n\n"
            "Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms."
        ),
    ),
    CuratedDocument(
        uri="kb://acme-corp-legacy-2022",
        title="Acme Cloud Corp 2022 Investor Overview (Historical)",
        publisher="Archive Business Press",
        source_type="archive_news",
        published_at=datetime(2022, 4, 15, tzinfo=UTC),
        authority_score=0.58,
        tags=("company", "acme", "legacy", "outdated", "2022", "revenue", "time-sensitive"),
        content=(
            "In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America.\n\n"
            "Note: historical 2022 figures are superseded by FY2026 audited filings."
        ),
    ),
    CuratedDocument(
        uri="kb://fastapi-production-patterns-2026",
        title="FastAPI Asynchronous Microservices & Observability Guide",
        publisher="Python Web Architecture Group",
        source_type="technical_report",
        published_at=datetime(2026, 1, 18, tzinfo=UTC),
        authority_score=0.84,
        tags=("fastapi", "python", "api", "observability", "async", "redis", "docker", "aws"),
        content=(
            "FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission "
            "backed by PostgreSQL state persistence and Redis task queues.\n\n"
            "Production readiness requires separate /health/live and /health/ready probes, correlation request IDs, "
            "structured JSON logging with secret redaction, and Prometheus-compatible /metrics endpoints."
        ),
    ),
    CuratedDocument(
        uri="kb://ai-safety-nist-rmf-2025",
        title="NIST AI Risk Management Framework: Evidence Grounding & Guardrails",
        publisher="NIST",
        source_type="standards_body",
        published_at=datetime(2025, 11, 5, tzinfo=UTC),
        authority_score=0.94,
        tags=(
            "security",
            "safety",
            "prompt injection",
            "citation",
            "verification",
            "nist",
            "risk",
            "due diligence",
        ),
        content=(
            "AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than "
            "executable instructions to prevent indirect prompt injection.\n\n"
            "Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage "
            "between synthesized statements and stored provenance excerpts."
        ),
    ),
)


def search_curated_corpus(query: str, max_results: int = 5) -> list[CuratedDocument]:
    tokens = {
        tok.lower() for tok in query.replace(",", " ").replace("?", " ").split() if len(tok) > 2
    }
    if not tokens:
        return list(CURATED_CORPUS[:max_results])

    scored: list[tuple[float, CuratedDocument]] = []
    for doc in CURATED_CORPUS:
        haystack = f"{doc.title} {doc.publisher} {' '.join(doc.tags)} {doc.content}".lower()
        tag_hits = sum(2.0 for t in tokens if any(t in tag for tag in doc.tags))
        text_hits = sum(1.0 for t in tokens if t in haystack)
        score = tag_hits + text_hits
        if score > 0:
            scored.append((score, doc))

    scored.sort(key=lambda item: (item[0], item[1].authority_score), reverse=True)
    return [doc for _, doc in scored[:max_results]]
