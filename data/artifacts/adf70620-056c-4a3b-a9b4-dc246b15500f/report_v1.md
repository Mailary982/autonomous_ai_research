# Single-Agent Baseline Report

## Objective
Design and evaluate an enterprise research platform using FastAPI microservices, pgvector hybrid retrieval, LangGraph stateful workflows, and NIST prompt injection guardrails

## Findings
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:4f2106e3-7515-4b0e-88cb-3a5bc90ccb69]
- Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:8bcf43f9-cf81-4924-a744-a69630787050]
- Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, product names, and numeric claims compared to dense embeddings alone. [ev:b6dbff52-2086-48ba-9f0a-3acbc0163780]
- Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables traceable claim-to-evidence provenance. [ev:2f988d8c-1e45-4465-856a-959660cfaf74]
- Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap. [ev:586bd975-db01-4479-b732-108076139ca5]

## Sources
- NIST AI Risk Management Framework: Evidence Grounding & Guardrails (`kb://ai-safety-nist-rmf-2025`)
- PostgreSQL pgvector Hybrid Search Best Practices (`kb://pgvector-hybrid-retrieval-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)