# Research Methodology, Provenance & Confidence Model

## Provenance Model
Every retrieved source is normalized into clean text, hashed with SHA-256 (`content_hash`) for deduplication, and segmented into paragraph/part chunks with explicit provenance locators (`paragraph:N`, `paragraph:N.part:M`).

## Claim Classification States
- `SUPPORTED`: Adequate authoritative stored evidence supports the claim.
- `PARTIALLY_SUPPORTED`: Supported by limited or lower-authority evidence.
- `CONFLICTED`: Material disagreement detected between independent credible sources.
- `UNSUPPORTED`: No valid evidence links exist; excluded from verified findings.
- `OUTDATED`: Supporting evidence exceeds freshness window on a time-sensitive query.

## Documented Confidence Formula
Confidence is computed deterministically from evidence characteristics—not LLM self-reporting:

```
confidence = clamp(
    0.40 * avg_source_authority
  + 0.25 * evidence_agreement
  + 0.15 * recency_score
  + 0.20 * verification_factor
  - conflict_penalty,
  0.05,
  0.98
)
```

- `avg_source_authority`: Classified from source domain/type (0.45–0.95).
- `evidence_agreement`: Ratio of supporting links to total supporting + contradicting links.
- `recency_score`: `1.0` (<= 1.5 yrs), `0.75` (<= 3.0 yrs), `0.40` (> 3.0 yrs).
- `verification_factor`: `1.0` (`SUPPORTED`), `0.65` (`PARTIALLY_SUPPORTED`), `0.45` (`CONFLICTED`), `0.35` (`OUTDATED`), `0.0` (`UNSUPPORTED`).
- `conflict_penalty`: `0.22` when contradicting evidence or material conflict is present.
