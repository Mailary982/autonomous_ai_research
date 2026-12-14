# Single-Agent Baseline Report

## Objective
Compare LangGraph and CrewAI for enterprise AI orchestration adoption

## Findings
- LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:c235bab5-50f3-4390-a46c-16c1c7268145]
- Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:85645db2-1119-45a3-82d6-4e0b906e04d1]
- Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:f1f2fafa-cee9-45dc-b59a-7aa3450801bb]
- CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:b1a93175-c4fe-44b1-a0fc-b57b93c76c63]
- CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:4841899c-aeb0-4702-9ddd-a288efc75594]

## Sources
- CrewAI Role-Based Multi-Agent Framework Evaluation (`kb://crewai-framework-overview-2026`)
- Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A) (`kb://ai-market-adoption-report-a-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)