# System Architecture

## Overview
The Autonomous AI Research & Decision Intelligence Platform uses an explicit, bounded LangGraph state machine rather than an unbounded autonomous agent loop.

```
User / Web UI
  -> FastAPI (/api/v1/research/runs) [Auth, Request ID, Validation]
  -> ResearchOrchestrator (LangGraph StateGraph)
       -> PlannerAgent (structured task DAG & budgets)
       -> Parallel ResearcherAgents (SearchTool + FetchSourceTool + StructuredDataTool)
       -> EvidenceStore (SHA-256 deduplication + chunk locators + hybrid embeddings)
       -> AnalystAgent (DocumentSearchTool + CalculatorTool + Candidate Claims)
       -> VerifierAgent (Claim status + deterministic confidence scoring)
       -> ConflictResolverAgent (Disagreement surfacing + uncertainty notes)
       -> SynthesizerAgent (11-section structured decision report)
       -> CitationValidatorAgent (Grounding & citation integrity gate)
       -> QualityGate & ReportArtifactTool (JSON/Markdown persistence)
```

## Task State Machine
- Normal flow: `PENDING -> READY -> RUNNING -> VERIFYING -> COMPLETE`
- Failure/recovery: `RUNNING -> FAILED -> RETRY_PENDING -> RUNNING` (bounded by `max_retries`)
- Terminal states: `COMPLETE`, `FAILED`, `CANCELLED`, `BLOCKED`

## Cross-Cutting Layers
- **Security**: API key auth (`AUTH_ENABLED`), SSRF/domain policy enforcement, prompt-injection sanitization, secret redaction, `AuditEvent` trail.
- **Observability**: Correlation `X-Request-ID`, structured JSON logs, `AgentExecution` & `ToolExecution` traces, `/metrics` endpoint.
- **Persistence**: 12 SQLAlchemy 2.0 models with Alembic migrations targeting PostgreSQL + `pgvector` (and SQLite for fast isolated tests).
