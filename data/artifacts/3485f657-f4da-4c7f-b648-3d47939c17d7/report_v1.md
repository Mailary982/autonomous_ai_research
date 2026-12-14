# Single-Agent Baseline Report

## Objective
Compare LangGraph and CrewAI for enterprise AI orchestration adoption

## Findings
- LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:70daeb2a-c594-46ac-992e-55e49dee11cd]
- Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:8fe7040e-5a5f-4bbe-85a4-19fd975a2351]
- Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:6495aef8-0e2b-4ecc-8b76-c0cc19e23776]
- CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:769288c8-02c1-4a25-9371-d645cfab4dec]
- CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:5160b110-f6d6-4524-a578-8bd97839b337]

## Sources
- CrewAI Role-Based Multi-Agent Framework Evaluation (`kb://crewai-framework-overview-2026`)
- Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A) (`kb://ai-market-adoption-report-a-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)