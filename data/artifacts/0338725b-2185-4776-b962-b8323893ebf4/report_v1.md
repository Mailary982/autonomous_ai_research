# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Analyze Acme Cloud Corp FY2026 annual revenue and gross margin' completed across 2 research tasks, ingesting 4 unique sources and 9 evidence excerpts. Of 8 extracted claims, 6 are fully SUPPORTED.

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
- **[SUPPORTED | conf=0.98]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:a1435f80-10c5-4714-acf1-eeac1d8b0d23]
- **[SUPPORTED | conf=0.98]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:45b00a8e-129e-4d93-b707-0e5018123088]
- **[SUPPORTED | conf=0.98]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:c03e80f6-bdd8-49cb-a895-c006b6d183f6]
- **[OUTDATED | conf=0.61]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:314c646f-c033-482d-8a2b-1cc4d6e008de]
- **[SUPPORTED | conf=0.98]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:e242578b-51b6-41e4-b5ef-a76e9e85f66c]
- **[SUPPORTED | conf=0.98]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:8e40c0ff-360c-4384-b32e-d37aba4b2d3b]
- **[SUPPORTED | conf=0.90]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:0d3479c1-255f-4553-8325-e3335a61396d]
- **[OUTDATED | conf=0.61]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:78816b86-e705-4d59-bda5-e70f85a2fc38]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.98): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:a1435f80-10c5-4714-acf1-eeac1d8b0d23]
- **SUPPORTED** (confidence 0.98): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:45b00a8e-129e-4d93-b707-0e5018123088]
- **SUPPORTED** (confidence 0.98): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:c03e80f6-bdd8-49cb-a895-c006b6d183f6]
- **OUTDATED** (confidence 0.61): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:314c646f-c033-482d-8a2b-1cc4d6e008de]
- **SUPPORTED** (confidence 0.98): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:e242578b-51b6-41e4-b5ef-a76e9e85f66c]
- **SUPPORTED** (confidence 0.98): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:8e40c0ff-360c-4384-b32e-d37aba4b2d3b]
- **SUPPORTED** (confidence 0.90): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:0d3479c1-255f-4553-8325-e3335a61396d]
- **OUTDATED** (confidence 0.61): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:78816b86-e705-4d59-bda5-e70f85a2fc38]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:c03e80f6-bdd8-49cb-a895-c006b6d183f6]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:8e40c0ff-360c-4384-b32e-d37aba4b2d3b]

## 8. Conflicting Evidence / Uncertainty
- Outdated source warning for claim 'In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusiv': Supporting source is 4.7 years old on a time-sensitive query.
- Outdated source warning for claim 'Note: historical 2022 figures are superseded by FY2026 audited filings.': Supporting source is 4.7 years old on a time-sensitive query.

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