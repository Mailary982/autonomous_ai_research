# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Analyze Acme Cloud Corp FY2026 annual revenue and gross margin' completed across 2 research tasks, ingesting 4 unique sources and 9 evidence excerpts. Of 8 extracted claims, 0 are fully SUPPORTED.

## 2. Research Question & Scope
Objective: Analyze Acme Cloud Corp FY2026 annual revenue and gross margin
Constraints: None specified
Sub-questions:
- What verified evidence addresses the primary objective: Analyze Acme Cloud Corp FY2026 annual revenue and gross margin?
- What quantitative metrics, benchmarks, or primary filings support these findings?
- What risks, limitations, outdated data, or conflicting sources affect the conclusion?

## 3. Methodology / Source Policy
Source policy: `public_web_safe`. External content was sanitized against prompt injection, deduplicated via SHA-256 content hashes, verified against stored evidence locators, and checked by the Citation Validator.

## 4. Key Findings
- **[PARTIALLY_SUPPORTED | conf=0.50]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:064a1a30-3bfe-4f27-80c1-6822a28eb1a4]
- **[PARTIALLY_SUPPORTED | conf=0.50]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:8ab62363-b0c7-4ee4-8414-0c9598bb62b6]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:63ac0257-e915-4a41-87a6-12dec96f0557]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2d154e95-23f9-4213-a65d-b2970db43d59]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:fb247530-d01b-40c7-b571-5c5ab496b94a]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:6d08a557-fdde-4bc4-8a54-813c06fe6e54]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:ebfea1f8-1663-42a7-9c72-e1f443a44631]
- **[PARTIALLY_SUPPORTED | conf=0.50]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:10a36b81-2fe2-4f2d-8090-255ef8d7882f]

## 5. Evidence-backed Analysis
- **PARTIALLY_SUPPORTED** (confidence 0.50): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:064a1a30-3bfe-4f27-80c1-6822a28eb1a4]
- **PARTIALLY_SUPPORTED** (confidence 0.50): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:8ab62363-b0c7-4ee4-8414-0c9598bb62b6]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:63ac0257-e915-4a41-87a6-12dec96f0557]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2d154e95-23f9-4213-a65d-b2970db43d59]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:fb247530-d01b-40c7-b571-5c5ab496b94a]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:6d08a557-fdde-4bc4-8a54-813c06fe6e54]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:ebfea1f8-1663-42a7-9c72-e1f443a44631]
- **PARTIALLY_SUPPORTED** (confidence 0.50): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:10a36b81-2fe2-4f2d-8090-255ef8d7882f]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2d154e95-23f9-4213-a65d-b2970db43d59]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:10a36b81-2fe2-4f2d-8090-255ef8d7882f]

## 8. Conflicting Evidence / Uncertainty
- No material source conflicts detected.

## 9. Recommendations or Decision Considerations
- Review any CONFLICTED or OUTDATED claims in the Evidence Explorer before making high-stakes decisions.
- Re-run targeted follow-up tasks if additional primary filings or real-time feeds are added to the allowlist.

## 10. Open Questions / Evidence Gaps
- No critical evidence gaps detected within the configured task scope.

## 11. Sources
- **Acme Cloud Corp FY2026 Annual Filing & Risk Summary** (SEC EDGAR Filings, auth=0.95) — `kb://acme-corp-10k-2026`
- **Acme Cloud Corp 2022 Investor Overview (Historical)** (Archive Business Press, auth=0.58) — `kb://acme-corp-legacy-2022`
- **Enterprise AI Platform Adoption Survey 2026 (Analyst Firm A)** (Northstar Tech Research, auth=0.76) — `kb://ai-market-adoption-report-a-2026`
- **NIST AI Risk Management Framework: Evidence Grounding & Guardrails** (NIST, auth=0.94) — `kb://ai-safety-nist-rmf-2025`