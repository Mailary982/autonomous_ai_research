# Autonomous AI Research & Decision Intelligence Platform

An evidence-grounded, observable multi-agent research platform built with **FastAPI**, **LangGraph**, **PostgreSQL + pgvector**, **Redis**, and **SQLAlchemy 2.0**.

## Core Capabilities
- **Bounded LangGraph Orchestration**: Explicit state machine (`validate_request -> plan -> execute_tasks -> analyze -> verify -> resolve_conflicts -> synthesize -> validate_citations -> quality_gate`) with task DAGs, parallel execution of independent tasks, bounded retries, stage checkpoints, cancel/resume, and step/tool/cost/runtime limits.
- **Specialist Agents & Single-Agent Baseline**: Typed Pydantic contracts for `Planner`, `Researcher`, `Analyst`, `Verifier`, `ConflictResolver`, `Synthesizer`, and `CitationValidator`, plus `SingleAgentBaseline` for ablation experiments.
- **Provenance & Evidence Store**: SHA-256 source deduplication, paragraph/part chunk locators, hybrid lexical + cosine vector retrieval, claim classification (`SUPPORTED`, `PARTIALLY_SUPPORTED`, `CONFLICTED`, `UNSUPPORTED`, `OUTDATED`), and a deterministic confidence scoring formula.
- **Controlled Tool Layer**: `SearchTool`, `FetchSourceTool` (SSRF & domain policy enforcement), `DocumentSearchTool`, `StructuredDataTool` (read-only allowlist), `CalculatorTool` (AST-parsed arithmetic), and `ReportArtifactTool`.
- **Security & Observability**: Prompt-injection sanitization, secret redaction, optional API key authentication (`AUTH_ENABLED=true`), `AuditEvent` trail, `AgentExecution`/`ToolExecution` traces, structured JSON logs, correlation `X-Request-ID`, and `/metrics`.
- **Interactive Web UI**: Served at `/ui` with research submission, run history, task graph viewer, claim & conflict explorer, evidence provenance viewer, clickable `[ev:...]` citations, execution traces, and feedback submission.

## Quickstart (Local)

```bash
# 1. Create and activate virtual environment, install dependencies
pip install -e ".[dev]"

# 2. Run API locally with SQLite (or configure PostgreSQL in .env)
set DATABASE_URL=sqlite:///./research.db
uvicorn app.main:app --reload
```

Open:
- Web UI: `http://127.0.0.1:8000/ui`
- OpenAPI docs: `http://127.0.0.1:8000/docs`
- Health probes: `/health/live`, `/health/ready`
- Metrics: `/metrics`

## Docker Compose Stack

```bash
docker compose up --build
```

Starts `postgres` (`pgvector/pgvector:pg16`), `redis` (`redis:7-alpine`), and `api` (runs `alembic upgrade head` on startup).

## API Endpoints (`/api/v1`)
- `POST /api/v1/research/runs` — Submit a research run
- `GET /api/v1/research/runs` — Paginated run history
- `GET /api/v1/research/runs/{id}` — Run details, plan, and task list
- `POST /api/v1/research/runs/{id}/cancel` — Cancel run
- `POST /api/v1/research/runs/{id}/resume` — Resume recoverable run
- `GET /api/v1/research/runs/{id}/tasks` — Task graph and statuses
- `GET /api/v1/research/runs/{id}/evidence` — Paginated evidence with source provenance
- `GET /api/v1/research/runs/{id}/claims` — Paginated claim verification results
- `GET /api/v1/research/runs/{id}/conflicts` — Surfaced conflicts and uncertainty notes
- `GET /api/v1/research/runs/{id}/report` — Final decision report + validation status
- `GET /api/v1/research/runs/{id}/trace` — Agent, tool, and audit trace
- `POST /api/v1/research/runs/{id}/feedback` — Submit report feedback

## Verification & Measured Evaluation

```bash
ruff check app tests scripts
mypy app
pytest
python scripts/run_evaluation.py
```

Measured on the 9-case `v1.0` benchmark (`data/evaluation/benchmark_v1.json`):
- `multi_agent_full`: `100.0%` run success, `100.0%` task completion, `100.0%` claim grounding, `100.0%` citation correctness, `100.0%` conflict detection, `100.0%` answer relevance, `185 ms` p50 (`216 ms` p95) latency.
- `single_agent_baseline`: `0.0%` conflict detection, `83.33%` answer relevance, `80 ms` p50 latency.

## Documentation
- [Architecture](docs/architecture.md)
- [Research Methodology & Confidence Model](docs/research-methodology.md)
- [Threat Model & Security Controls](docs/threat-model.md)
- [Evaluation & Ablations](docs/evaluation.md)
- [ADRs](docs/decisions/0001-langgraph-over-unbounded-loops.md)
- [AWS Deployment Guide](infra/aws/README.md)
