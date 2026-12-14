# ADR 0001: LangGraph Stateful Orchestration Over Unbounded Agent Loops

## Status
Accepted

## Context
Unbounded ReAct/chat loops can stall, exceed token budgets, hide task failures, and make partial recovery impossible.

## Decision
Use LangGraph `StateGraph` with explicit nodes (`validate_request -> plan -> execute_tasks -> analyze -> verify -> resolve_conflicts -> synthesize -> validate_citations -> quality_gate`), persistent `ResearchTask` states, and stage-level JSON checkpoints.

## Consequences
- Deterministic state transitions and bounded step/tool/cost budgets.
- Safe task-level retries (`RETRY_PENDING`) and run pause/resume.
- Clear ablation comparison against a single-agent baseline.
