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
- **[PARTIALLY_SUPPORTED | conf=0.50]** Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:04bfb39f-11dc-4147-be5d-816cc0df6a4b]
- **[PARTIALLY_SUPPORTED | conf=0.50]** CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:f352e4a4-0def-4d52-b04e-7ab3977b0a78]
- **[CONFLICTED | conf=0.45]** For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:b4ab60d7-1457-4652-b371-cf44e24af8e4]
- **[CONFLICTED | conf=0.45]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:6cbc29fc-5a84-4136-a596-72e581117f61]
- **[PARTIALLY_SUPPORTED | conf=0.50]** LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:bec035a7-2756-4853-89f3-b343e1fa5b5f]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:f60f47dc-735b-4b96-81a3-85acfa255066]
- **[PARTIALLY_SUPPORTED | conf=0.50]** FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:a640fc14-7203-4058-9c92-3f39e8d83a7d]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:aa6ded1e-aad9-4a05-9bcf-863d55a94c48]
- **[PARTIALLY_SUPPORTED | conf=0.50]** CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:e51e1c5c-d400-4952-8f7a-ec670e3e4e24]
- **[CONFLICTED | conf=0.45]** Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:28ded53d-cec3-47a2-bd0e-39f77766f79f]

## 5. Evidence-backed Analysis
- **PARTIALLY_SUPPORTED** (confidence 0.50): Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:04bfb39f-11dc-4147-be5d-816cc0df6a4b]
- **PARTIALLY_SUPPORTED** (confidence 0.50): CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:f352e4a4-0def-4d52-b04e-7ab3977b0a78]
- **CONFLICTED** (confidence 0.45): For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:b4ab60d7-1457-4652-b371-cf44e24af8e4]
- **CONFLICTED** (confidence 0.45): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:6cbc29fc-5a84-4136-a596-72e581117f61]
- **PARTIALLY_SUPPORTED** (confidence 0.50): LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:bec035a7-2756-4853-89f3-b343e1fa5b5f]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:f60f47dc-735b-4b96-81a3-85acfa255066]
- **PARTIALLY_SUPPORTED** (confidence 0.50): FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:a640fc14-7203-4058-9c92-3f39e8d83a7d]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:aa6ded1e-aad9-4a05-9bcf-863d55a94c48]
- **PARTIALLY_SUPPORTED** (confidence 0.50): CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:e51e1c5c-d400-4952-8f7a-ec670e3e4e24]
- **CONFLICTED** (confidence 0.45): Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:28ded53d-cec3-47a2-bd0e-39f77766f79f]

## 6. Comparisons / Decision Matrix
- See Key Findings for qualitative and quantitative comparisons.

## 7. Risks & Counterarguments
- Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:aa6ded1e-aad9-4a05-9bcf-863d55a94c48]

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