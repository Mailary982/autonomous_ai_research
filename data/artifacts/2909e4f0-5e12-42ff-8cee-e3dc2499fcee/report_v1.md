# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Evaluate Acme Cloud Corp risks and competitors' completed across 2 research tasks, ingesting 4 unique sources and 9 evidence excerpts. Of 8 extracted claims, 6 are fully SUPPORTED.

## 2. Research Question & Scope
Objective: Evaluate Acme Cloud Corp risks and competitors
Constraints: None specified
Sub-questions:
- What verified evidence addresses the primary objective: Evaluate Acme Cloud Corp risks and competitors?
- What quantitative metrics, benchmarks, or primary filings support these findings?
- What risks, limitations, outdated data, or conflicting sources affect the conclusion?

## 3. Methodology / Source Policy
Source policy: `public_web_safe`. External content was sanitized against prompt injection, deduplicated via SHA-256 content hashes, verified against stored evidence locators, and checked by the Citation Validator.

## 4. Key Findings
- **[SUPPORTED | conf=0.98]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:74b25a76-835f-4191-91a9-b53340954085]
- **[SUPPORTED | conf=0.98]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:208e2206-a01d-4884-8064-a2fc5e22f172]
- **[SUPPORTED | conf=0.98]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:93f31732-1653-4a2e-a49f-a29c6feed2a9]
- **[PARTIALLY_SUPPORTED | conf=0.67]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:8a9910c4-5de9-463a-8a78-f32c1b24d1bf]
- **[SUPPORTED | conf=0.98]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:4db2360f-62eb-4ed7-9fae-212de5d42bc1]
- **[SUPPORTED | conf=0.98]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:1898232b-a7ca-4d90-907f-53b9ad013832]
- **[SUPPORTED | conf=0.90]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:ac8fa39b-4b1e-45e1-a703-ab8963ab2434]
- **[PARTIALLY_SUPPORTED | conf=0.67]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:b8d68ba8-f7dd-4d18-a6e0-9eabf9be7430]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.98): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:74b25a76-835f-4191-91a9-b53340954085]
- **SUPPORTED** (confidence 0.98): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:208e2206-a01d-4884-8064-a2fc5e22f172]
- **SUPPORTED** (confidence 0.98): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:93f31732-1653-4a2e-a49f-a29c6feed2a9]
- **PARTIALLY_SUPPORTED** (confidence 0.67): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:8a9910c4-5de9-463a-8a78-f32c1b24d1bf]
- **SUPPORTED** (confidence 0.98): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:4db2360f-62eb-4ed7-9fae-212de5d42bc1]
- **SUPPORTED** (confidence 0.98): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:1898232b-a7ca-4d90-907f-53b9ad013832]
- **SUPPORTED** (confidence 0.90): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:ac8fa39b-4b1e-45e1-a703-ab8963ab2434]
- **PARTIALLY_SUPPORTED** (confidence 0.67): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:b8d68ba8-f7dd-4d18-a6e0-9eabf9be7430]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:208e2206-a01d-4884-8064-a2fc5e22f172]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:1898232b-a7ca-4d90-907f-53b9ad013832]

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