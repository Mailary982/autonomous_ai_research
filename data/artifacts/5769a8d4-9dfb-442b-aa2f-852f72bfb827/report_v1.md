# Single-Agent Baseline Report

## Objective
Design and evaluate an enterprise research platform using FastAPI microservices, pgvector hybrid retrieval, LangGraph stateful workflows, and NIST prompt injection guardrails

## Findings
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:27026f51-1bc0-45e3-8b99-b3e35d704131]
- Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:f57f270f-32ab-4fd7-bcc3-dc139aaec4c0]
- Combining pgvector HNSW cosine similarity with PostgreSQL lexical scoring improves recall on exact identifiers, product names, and numeric claims compared to dense embeddings alone. [ev:90d0a4cd-362d-4f99-a718-5a935a1ce1b2]
- Storing SHA-256 content hashes alongside chunk locators prevents duplicate document ingestion and enables traceable claim-to-evidence provenance. [ev:aa981e4c-558d-4b79-a91d-e26aec0d66df]
- Hybrid retrieval pipelines typically score candidates using weighted semantic cosine similarity and lexical overlap. [ev:0248e48e-0d6a-4620-9960-e72a7a97e204]

## Sources
- NIST AI Risk Management Framework: Evidence Grounding & Guardrails (`kb://ai-safety-nist-rmf-2025`)
- PostgreSQL pgvector Hybrid Search Best Practices (`kb://pgvector-hybrid-retrieval-2026`)
- LangGraph Stateful Multi-Agent Orchestration Reference (`kb://langgraph-architecture-2026`)