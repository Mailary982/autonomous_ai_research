# Single-Agent Baseline Report

## Objective
Compare LangGraph and CrewAI for enterprise AI orchestration adoption

## Findings
- LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:a945d29c-29f4-436f-ab33-094e2b083424]
- Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:b1041875-8100-4665-99b1-314101ab2a9b]
- Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:4d4636ba-719e-4c81-92f2-6808f30162b2]
- CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:04757380-a862-42b0-ac29-fd8a60dc56f1]
- CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:6478eacd-a077-4639-96f8-481d53606456]

## Sources
- CrewAI Role-Based Multi-Agent Framework Evaluation (`kb://crewai-framework-overview-2026`)
- Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A) (`kb://ai-market-adoption-report-a-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)