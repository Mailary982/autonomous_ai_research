# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Compare LangGraph and CrewAI for enterprise AI orchestration adoption' completed across 3 research tasks, ingesting 6 unique sources and 14 evidence excerpts. Of 9 extracted claims, 6 are fully SUPPORTED and 3 are CONFLICTED.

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
- **[SUPPORTED | conf=0.96]** Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:344805c5-2afb-489a-9407-7cc24a5c3281]
- **[CONFLICTED | conf=0.45]** For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:9730dee8-2f3c-4bba-b900-bb4d7758561e]
- **[CONFLICTED | conf=0.45]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:9fc92080-b35a-4e7e-9e64-f04ef83950bb]
- **[CONFLICTED | conf=0.45]** Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:7facf20e-7d8a-4b7b-9a56-4dba35171933]
- **[SUPPORTED | conf=0.96]** Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:467e4ea4-6342-4a15-8db6-c33e874c6667]
- **[SUPPORTED | conf=0.96]** LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:f464191e-3a43-4177-8621-54864d6505f4]
- **[SUPPORTED | conf=0.92]** Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:364ee504-eaab-4032-83cb-541f45c93132]
- **[SUPPORTED | conf=0.91]** CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:df66e1c5-a2f8-4a28-959b-59d8512ee377]
- **[SUPPORTED | conf=0.91]** CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:0ba6371f-45c9-4a63-bb5e-2f60f60cf9a0]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.96): Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:344805c5-2afb-489a-9407-7cc24a5c3281]
- **CONFLICTED** (confidence 0.45): For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, engineers frequently prefer explicit DAG or state-graph orchestration. [ev:9730dee8-2f3c-4bba-b900-bb4d7758561e]
- **CONFLICTED** (confidence 0.45): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:9fc92080-b35a-4e7e-9e64-f04ef83950bb]
- **CONFLICTED** (confidence 0.45): Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting with higher analyst estimates because many firms deferred production rollouts. [ev:7facf20e-7d8a-4b7b-9a56-4dba35171933]
- **SUPPORTED** (confidence 0.96): Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:467e4ea4-6342-4a15-8db6-c33e874c6667]
- **SUPPORTED** (confidence 0.96): LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:f464191e-3a43-4177-8621-54864d6505f4]
- **SUPPORTED** (confidence 0.92): Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:364ee504-eaab-4032-83cb-541f45c93132]
- **SUPPORTED** (confidence 0.91): CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:df66e1c5-a2f8-4a28-959b-59d8512ee377]
- **SUPPORTED** (confidence 0.91): CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:0ba6371f-45c9-4a63-bb5e-2f60f60cf9a0]

## 6. Comparisons / Decision Matrix
- See Key Findings for qualitative and quantitative comparisons.

## 7. Risks & Counterarguments
- Meridian Risk Institute found that only 31% of surveyed enterprises achieved full production deployment of autonomous agentic workflows in 2026, while 69% remained in pilot or sandbox stages due to hallucination and auditability concerns. [ev:364ee504-eaab-4032-83cb-541f45c93132]

## 8. Conflicting Evidence / Uncertainty
- Material disagreement on enterprise, orchestration: 'Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting wit' vs 'For regulated enterprise workflows requiring deterministic citation gates and pause/resume state inspection, e' — Sources diverge on methodology, scope, or reporting period; both figures are preserved with reduced confidence rather than choosing one silently.
- Material disagreement on analyst, enterprise, firm, grew: 'Analyst Firm B estimates enterprise AI orchestration spending grew 19% year-over-year in 2026, conflicting wit' vs 'Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven' — Sources diverge on methodology, scope, or reporting period; both figures are preserved with reduced confidence rather than choosing one silently.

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