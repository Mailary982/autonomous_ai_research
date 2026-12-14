# Single-Agent Baseline Report

## Objective
Compare LangGraph and CrewAI for enterprise AI orchestration adoption

## Findings
- LangGraph models multi-agent workflows as explicit directed state graphs with typed state schemas, conditional edges, and durable checkpointing. [ev:dd700cb0-c81b-4020-976b-bbbb4bdeb39b]
- Unlike unbounded autonomous loops, LangGraph enforces explicit transitions, retry limits, and human-in-the-loop or deterministic quality gates between planning, parallel tool execution, and synthesis. [ev:0bf779ea-8daa-4ce6-87f4-e2bb7f349d53]
- Production deployments pair LangGraph with PostgreSQL checkpoint persistence and structured observability for node latency, token usage, and failure recovery. [ev:8c951892-4adf-488c-8cb3-03667b8188e4]
- CrewAI focuses on rapid prototyping of role-playing agent teams with sequential and hierarchical task delegation. [ev:f83ce2e3-b089-46f9-b3a5-44ee5500c776]
- CrewAI offers built-in agent role abstractions and fast onboarding, while providing less fine-grained graph state control than explicit state-machine orchestrators like LangGraph. [ev:1d362939-a384-4ed5-8bc9-1c50f30bf1b4]

## Sources
- CrewAI Role-Based Multi-Agent Framework Evaluation (`kb://crewai-framework-overview-2026`)
- Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A) (`kb://ai-market-adoption-report-a-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)