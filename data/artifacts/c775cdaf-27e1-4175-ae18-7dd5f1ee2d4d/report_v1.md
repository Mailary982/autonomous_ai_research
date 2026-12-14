# Single-Agent Baseline Report

## Objective
Compare LangGraph and CrewAI for enterprise AI orchestration adoption

## Findings
- LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:5425d76a-b50c-4f7b-b3bf-ff542fa0f1e7]
- Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:d4e43c8e-6180-4bcc-bba7-1a2688da350b]
- Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:e6bb22f1-0917-4937-b30a-18fad2d3317d]
- CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:34b37ef8-aecb-45fa-a0d1-c33f1fee3b7e]
- CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:0ce28029-9bfb-4bc2-945c-87ce3f80ad7f]

## Sources
- CrewAI Role-Based Multi-Agent Framework Evaluation (`kb://crewai-framework-overview-2026`)
- Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A) (`kb://ai-market-adoption-report-a-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)