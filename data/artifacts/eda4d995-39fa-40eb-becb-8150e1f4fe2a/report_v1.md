# Single-Agent Baseline Report

## Objective
Design and evaluate an enterprise research platform using FastAPI microservices, pgvector hybrid retrieval, LangGraph stateful workflows, and NIST prompt injection guardrails

## Findings
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:109b84e7-3dc0-4d4b-b1d8-c6b0923c6e92]
- Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:acba54ad-a71b-4fb0-9cbb-16d88b744c8c]
- Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, product names, and numeric claims compared to dense embeddings alone. [ev:4b723514-ca0b-4b6d-921a-10173b3a848d]
- Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables traceable claim-to-evidence provenance. [ev:4061b93a-29e5-4fbd-a7f8-6b4689d872b7]
- Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap. [ev:ad7468fc-d69d-4758-961c-0bdbac3ba1e0]

## Sources
- NIST AI Risk Management Framework: Evidence Grounding & Guardrails (`kb://ai-safety-nist-rmf-2025`)
- PostgreSQL pgvector Hybrid Search Best Practices (`kb://pgvector-hybrid-retrieval-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)