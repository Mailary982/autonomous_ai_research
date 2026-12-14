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
- **[SUPPORTED | conf=0.98]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:ba8bf5bb-f3cd-49e4-b805-66a58e758799]
- **[SUPPORTED | conf=0.98]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:905e042a-7549-4687-bbd2-06f2300c7bfd]
- **[SUPPORTED | conf=0.98]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:b288850c-b12d-4d4e-9ca4-2d779d87a1d2]
- **[OUTDATED | conf=0.61]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:68206946-82dd-4494-ab8f-9b9574579f96]
- **[SUPPORTED | conf=0.98]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:d9a04b1d-6e5e-4f19-b3fd-0c2c02448060]
- **[SUPPORTED | conf=0.98]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:09e27b51-89c7-4b7b-b976-e8ee430823e8]
- **[SUPPORTED | conf=0.90]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:a305a25e-b7c7-4800-a312-387d7b525f46]
- **[OUTDATED | conf=0.61]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:df7be33f-b223-4631-afef-bf1c1c0a63fd]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.98): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:ba8bf5bb-f3cd-49e4-b805-66a58e758799]
- **SUPPORTED** (confidence 0.98): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:905e042a-7549-4687-bbd2-06f2300c7bfd]
- **SUPPORTED** (confidence 0.98): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:b288850c-b12d-4d4e-9ca4-2d779d87a1d2]
- **OUTDATED** (confidence 0.61): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:68206946-82dd-4494-ab8f-9b9574579f96]
- **SUPPORTED** (confidence 0.98): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:d9a04b1d-6e5e-4f19-b3fd-0c2c02448060]
- **SUPPORTED** (confidence 0.98): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:09e27b51-89c7-4b7b-b976-e8ee430823e8]
- **SUPPORTED** (confidence 0.90): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:a305a25e-b7c7-4800-a312-387d7b525f46]
- **OUTDATED** (confidence 0.61): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:df7be33f-b223-4631-afef-bf1c1c0a63fd]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:b288850c-b12d-4d4e-9ca4-2d779d87a1d2]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:09e27b51-89c7-4b7b-b976-e8ee430823e8]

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