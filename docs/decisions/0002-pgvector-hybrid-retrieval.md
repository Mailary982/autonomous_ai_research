# ADR 0002: Hybrid Lexical + Vector Retrieval in Evidence Store

## Status
Accepted

## Context
Pure semantic vector search can miss exact product names, fiscal years, and numeric metrics, while pure keyword matching misses paraphrased concepts.

## Decision
Store deterministic embeddings alongside clean chunk excerpts in `Evidence` (backed by PostgreSQL `pgvector` in production and JSON vectors in SQLite tests), and score candidates using hybrid fusion (`0.55 * lexical + 0.35 * cosine + 0.10 * quality_score`).

## Consequences
- High recall on both exact identifiers (`FY2026`, `1,240`) and conceptual queries.
- Zero external database dependencies required to run the full CI/test suite.
