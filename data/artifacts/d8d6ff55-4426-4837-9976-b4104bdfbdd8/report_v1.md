# Single-Agent Baseline Report

## Objective
Design and evaluate an enterprise research platform using FastAPI microservices, pgvector hybrid retrieval, LangGraph stateful workflows, and NIST prompt injection guardrails

## Findings
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:f7f7c49f-54b9-430f-9b38-920970256ad0]
- Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:a4ff8cee-93f0-4230-bf48-2264ab02b9ff]
- Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, product names, and numeric claims compared to dense embeddings alone. [ev:0a2c44a2-b2e9-41ff-9e60-6fd81f7438a9]
- Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables traceable claim-to-evidence provenance. [ev:72767bcf-aae2-4605-8b67-808f36cf551d]
- Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap. [ev:eb67d4df-d5e6-4adf-adf5-70d7d2c591b5]

## Sources
- NIST AI Risk Management Framework: Evidence Grounding & Guardrails (`kb://ai-safety-nist-rmf-2025`)
- PostgreSQL pgvector Hybrid Search Best Practices (`kb://pgvector-hybrid-retrieval-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)