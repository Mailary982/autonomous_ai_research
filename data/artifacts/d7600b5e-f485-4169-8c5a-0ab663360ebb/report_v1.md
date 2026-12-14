# Autonomous Research Decision Report

## 1. Executive Summary
Investigation of 'Evaluate Acme Cloud Corp risks and competitors' completed across 2 research tasks, ingesting 4 unique sources and 9 evidence excerpts. Of 8 extracted claims, 0 are fully SUPPORTED.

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
- **[PARTIALLY_SUPPORTED | conf=0.50]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:b0136585-7c49-4797-a294-6deb52ddb127]
- **[PARTIALLY_SUPPORTED | conf=0.50]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:d2c14999-142b-4fcb-9b00-eeb2f1ff7b9f]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:81586242-b51f-4fde-8fe1-d0d956e348a8]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:88faf8d5-96b8-4a22-8dbb-0a55aab36b6a]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:68d740f1-177e-49c9-964e-3e601d603a1e]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:48d5d5b6-7694-449d-9fc5-624d8ea42d54]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:03aa9bba-7694-4daa-95e3-70cc4ef77bf0]
- **[PARTIALLY_SUPPORTED | conf=0.50]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:2d539624-d8ec-4a48-87be-7787d06566bd]

## 5. Evidence-backed Analysis
- **PARTIALLY_SUPPORTED** (confidence 0.50): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:b0136585-7c49-4797-a294-6deb52ddb127]
- **PARTIALLY_SUPPORTED** (confidence 0.50): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:d2c14999-142b-4fcb-9b00-eeb2f1ff7b9f]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:81586242-b51f-4fde-8fe1-d0d956e348a8]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:88faf8d5-96b8-4a22-8dbb-0a55aab36b6a]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:68d740f1-177e-49c9-964e-3e601d603a1e]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:48d5d5b6-7694-449d-9fc5-624d8ea42d54]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:03aa9bba-7694-4daa-95e3-70cc4ef77bf0]
- **PARTIALLY_SUPPORTED** (confidence 0.50): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:2d539624-d8ec-4a48-87be-7787d06566bd]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:81586242-b51f-4fde-8fe1-d0d956e348a8]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:2d539624-d8ec-4a48-87be-7787d06566bd]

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