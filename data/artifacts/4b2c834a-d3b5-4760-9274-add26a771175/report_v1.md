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
- **[SUPPORTED | conf=0.98]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:661b7fb8-c1b8-4c19-aeb5-b7f7ad7da462]
- **[SUPPORTED | conf=0.98]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:567e27fe-1bc4-4d65-8010-755ee5a5e937]
- **[SUPPORTED | conf=0.98]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:0f368659-a33c-4ae9-95d6-36ebf7472463]
- **[PARTIALLY_SUPPORTED | conf=0.67]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:2e3bbc47-515b-4b55-b2b0-11513f34bed0]
- **[SUPPORTED | conf=0.98]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:ce63cb1a-6f9e-4a56-8f95-209d3fe70729]
- **[SUPPORTED | conf=0.98]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:30171917-dbbf-4934-a01e-444d8ab66550]
- **[SUPPORTED | conf=0.90]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:13f95479-2115-4f8e-9c9c-b2e08f0a6a33]
- **[PARTIALLY_SUPPORTED | conf=0.67]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:f2bef25d-9f18-46ed-a67b-c50b51fbeaff]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.98): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:661b7fb8-c1b8-4c19-aeb5-b7f7ad7da462]
- **SUPPORTED** (confidence 0.98): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:567e27fe-1bc4-4d65-8010-755ee5a5e937]
- **SUPPORTED** (confidence 0.98): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:0f368659-a33c-4ae9-95d6-36ebf7472463]
- **PARTIALLY_SUPPORTED** (confidence 0.67): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:2e3bbc47-515b-4b55-b2b0-11513f34bed0]
- **SUPPORTED** (confidence 0.98): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:ce63cb1a-6f9e-4a56-8f95-209d3fe70729]
- **SUPPORTED** (confidence 0.98): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:30171917-dbbf-4934-a01e-444d8ab66550]
- **SUPPORTED** (confidence 0.90): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:13f95479-2115-4f8e-9c9c-b2e08f0a6a33]
- **PARTIALLY_SUPPORTED** (confidence 0.67): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:f2bef25d-9f18-46ed-a67b-c50b51fbeaff]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:567e27fe-1bc4-4d65-8010-755ee5a5e937]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:30171917-dbbf-4934-a01e-444d8ab66550]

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