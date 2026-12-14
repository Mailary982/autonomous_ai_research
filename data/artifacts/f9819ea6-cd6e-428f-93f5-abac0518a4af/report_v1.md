# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Compare LangGraph and CrewAI for enterprise AI orchestration adoption' completed across 3 research tasks, ingesting 6 unique sources and 14 evidence excerpts. Of 10 extracted claims, 7 are fully SUPPORTED and 3 are CONFLICTED.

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
- **[SUPPORTED | conf=0.96]** Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:fbe945dd-97b7-419d-bdf3-2e35c9797974]
- **[SUPPORTED | conf=0.91]** CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:15d9eac3-ca0e-42e2-92fa-42ee9e65a55f]
- **[CONFLICTED | conf=0.45]** For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:9429b143-f8b2-42b7-9412-5b7ea55188fc]
- **[CONFLICTED | conf=0.45]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:63dab192-2963-4cab-9142-6ea717b145a0]
- **[SUPPORTED | conf=0.96]** LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:f8881856-fccd-4b00-9556-aa8f1266137a]
- **[SUPPORTED | conf=0.96]** Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:f49a0f8e-7526-4ac8-8f33-452c5768c20b]
- **[SUPPORTED | conf=0.94]** FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:88543ec9-52b9-487d-aa95-c3e5afff7d3e]
- **[SUPPORTED | conf=0.92]** Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:19f12117-7f6a-4330-b63b-7e996bd2883d]
- **[SUPPORTED | conf=0.91]** CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:dda76a90-540e-4c73-a0f3-55ad9ecf0c70]
- **[CONFLICTED | conf=0.45]** Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:a3279c46-f333-4530-8b88-5bbf50777cf9]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.96): Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:fbe945dd-97b7-419d-bdf3-2e35c9797974]
- **SUPPORTED** (confidence 0.91): CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:15d9eac3-ca0e-42e2-92fa-42ee9e65a55f]
- **CONFLICTED** (confidence 0.45): For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:9429b143-f8b2-42b7-9412-5b7ea55188fc]
- **CONFLICTED** (confidence 0.45): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:63dab192-2963-4cab-9142-6ea717b145a0]
- **SUPPORTED** (confidence 0.96): LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:f8881856-fccd-4b00-9556-aa8f1266137a]
- **SUPPORTED** (confidence 0.96): Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:f49a0f8e-7526-4ac8-8f33-452c5768c20b]
- **SUPPORTED** (confidence 0.94): FastAPI provides automatic OpenAPI schema validation through Pydantic v2 and supports asynchronous job submission backed by PostgreSQL state persistence and Redis task queues. [ev:88543ec9-52b9-487d-aa95-c3e5afff7d3e]
- **SUPPORTED** (confidence 0.92): Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:19f12117-7f6a-4330-b63b-7e996bd2883d]
- **SUPPORTED** (confidence 0.91): CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:dda76a90-540e-4c73-a0f3-55ad9ecf0c70]
- **CONFLICTED** (confidence 0.45): Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:a3279c46-f333-4530-8b88-5bbf50777cf9]

## 6. Comparisons / Decision Matrix
- See Key Findings for qualitative and quantitative comparisons.

## 7. Risks & Counterarguments
- Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:19f12117-7f6a-4330-b63b-7e996bd2883d]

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