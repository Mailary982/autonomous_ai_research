# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Compare LangGraph and CrewAI for enterprise AI orchestration adoption' completed across 3 research tasks, ingesting 6 unique sources and 14 evidence excerpts. Of 10 extracted claims, 0 are fully SUPPORTED and 3 are CONFLICTED.

## 2. Research Question & Scope
Objective: Compare LangGraph and CrewAI for enterprise AI orchestration adoption
Constraints: None specified
Sub-questions:
- What are the capabilities, architecture, and strengths of LangGraph?
- What are the capabilities, architecture, and strengths of CrewAI?
- What risks, limitations, or conflicting findings exist when comparing LangGraph and CrewAI?

## 3. Methodology / Source Policy
Source policy: `public_web_safe`. External content was sanitized against prompt injection, deduplicated via SHA-256 content hashes, verified against stored evidence locators, and checked by the Citation Validator.

## 4. Key Findings
- **[PARTIALLY_SUPPORTED | conf=0.50]** Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:fbdadd4b-7f5c-40b0-9d00-62130433db3b]
- **[PARTIALLY_SUPPORTED | conf=0.50]** CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:e07823bd-4dc3-4a5b-a9b9-69f4f54717eb]
- **[CONFLICTED | conf=0.45]** For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:5eb71414-08e7-4a8a-ab22-69e710153e6c]
- **[CONFLICTED | conf=0.45]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:34a84a40-8f1c-4cb2-9c4d-6c8ffa839f5f]
- **[PARTIALLY_SUPPORTED | conf=0.50]** LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:7335e47a-6177-4d7d-8873-69ae2b9cb66f]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:cc202670-920d-4e48-85a4-703af21de2ea]
- **[PARTIALLY_SUPPORTED | conf=0.50]** FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:8ec41b3b-7961-44dd-977d-0dc685ddce90]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:2b9c3c60-f7a2-4a09-b559-e3771373b9ef]
- **[PARTIALLY_SUPPORTED | conf=0.50]** CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:7bacab64-7924-4c58-b1da-a8a1b05baedb]
- **[CONFLICTED | conf=0.45]** Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:5da4318c-1484-401b-bf9c-a965cca9da79]

## 5. Evidence-backed Analysis
- **PARTIALLY_SUPPORTED** (confidence 0.50): Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:fbdadd4b-7f5c-40b0-9d00-62130433db3b]
- **PARTIALLY_SUPPORTED** (confidence 0.50): CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:e07823bd-4dc3-4a5b-a9b9-69f4f54717eb]
- **CONFLICTED** (confidence 0.45): For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:5eb71414-08e7-4a8a-ab22-69e710153e6c]
- **CONFLICTED** (confidence 0.45): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:34a84a40-8f1c-4cb2-9c4d-6c8ffa839f5f]
- **PARTIALLY_SUPPORTED** (confidence 0.50): LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:7335e47a-6177-4d7d-8873-69ae2b9cb66f]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:cc202670-920d-4e48-85a4-703af21de2ea]
- **PARTIALLY_SUPPORTED** (confidence 0.50): FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:8ec41b3b-7961-44dd-977d-0dc685ddce90]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:2b9c3c60-f7a2-4a09-b559-e3771373b9ef]
- **PARTIALLY_SUPPORTED** (confidence 0.50): CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:7bacab64-7924-4c58-b1da-a8a1b05baedb]
- **CONFLICTED** (confidence 0.45): Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:5da4318c-1484-401b-bf9c-a965cca9da79]

## 6. Comparisons / Decision Matrix
- See Key Findings for qualitative and quantitative comparisons.

## 7. Risks & Counterarguments
- Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:2b9c3c60-f7a2-4a09-b559-e3771373b9ef]

## 8. Conflicting Evidence / Uncertainty
- Material disagreement on enterprise, orchestration: 'For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, e' vs 'Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting wit' — Sources diverge on methodology, scope, or reporting period; both figures are preserved with reduced confidence rather than choosing one silently.
- Material disagreement on analyst, enterprise, firm, grew: 'Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven' vs 'Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting wit' — Sources diverge on methodology, scope, or reporting period; both figures are preserved with reduced confidence rather than choosing one silently.

## 9. Recommendations or Decision Considerations
- Review any CONFLICTED or OUTDATED claims in the Evidence Explorer before making high-stakes decisions.
- Re-run targeted follow-up tasks if additional primary filings or real-time feeds are added to the allowlist.

## 10. Open Questions / Evidence Gaps
- No critical evidence gaps detected within the configured task scope.

## 11. Sources
- **LangGraph Stateful Multi-Agent Orchestration Reference** (LangChain Engineering Docs, auth=0.9) — `kb://langgraph-architecture-2026`
- **NIST AI Risk Management Framework: Evidence Grounding & Guardrails** (NIST, auth=0.94) — `kb://ai-safety-nist-rmf-2025`
- **FastAPI Asynchronous Microservices & Observability Guide** (Python Web Architecture Group, auth=0.84) — `kb://fastapi-production-patterns-2026`
- **CrewAI Role-Based Multi-Agent Framework Evaluation** (Enterprise AI Engineering Review, auth=0.78) — `kb://crewai-framework-overview-2026`
- **Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A)** (Northstar Tech Research, auth=0.76) — `kb://ai-market-adoption-report-a-2026`
- **Enterprise GenAI Governance & ROI Audit 2026 (Analyst Firm B)** (Meridian Risk Institute, auth=0.8) — `kb://ai-market-adoption-report-b-2026`