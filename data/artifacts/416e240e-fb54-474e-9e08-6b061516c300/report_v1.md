# Single-Agent Baseline Report

## Objective
Design and evaluate an enterprise research platform using FastAPI microservices, pgvector hybrid retrieval, LangGraph stateful workflows, and NIST prompt injection guardrails

## Findings
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:86733aca-dae8-4668-96bf-c539a1eced2b]
- Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:d94ac5e1-bde2-48f2-912c-e6a3a794619c]
- Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, product names, and numeric claims compared to dense embeddings alone. [ev:7cfeb35b-e625-433f-a59f-aa60a5456657]
- Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables traceable claim-to-evidence provenance. [ev:ecd7c7d7-6345-4372-85d1-87e98d7b3ff6]
- Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap. [ev:b542cca8-d8c3-48e6-9d33-3edadb5d2bee]

## Sources
- NIST AI Risk Management Framework: Evidence Grounding & Guardrails (`kb://ai-safety-nist-rmf-2025`)
- PostgreSQL pgvector Hybrid Search Best Practices (`kb://pgvector-hybrid-retrieval-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)