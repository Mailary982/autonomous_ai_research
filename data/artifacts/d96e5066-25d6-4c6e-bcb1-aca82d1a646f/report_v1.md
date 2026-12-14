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
- **[SUPPORTED | conf=0.98]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:ab9c3d0a-9045-4e8a-a0fc-e5dc3ad0ddf1]
- **[SUPPORTED | conf=0.98]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2af406c9-8c25-4c14-8ac7-f1432611236f]
- **[SUPPORTED | conf=0.98]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:739c5316-927c-47aa-b0c6-9542fbf590ad]
- **[PARTIALLY_SUPPORTED | conf=0.67]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:baa9fdd6-6657-4f5f-884b-4d8653a9e621]
- **[SUPPORTED | conf=0.98]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:a3e7f6f4-0306-46ed-a731-1328794e9cb9]
- **[SUPPORTED | conf=0.98]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:61736026-1cf6-45cf-9227-e0c902c3fc01]
- **[SUPPORTED | conf=0.90]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:8e58c4fb-1171-43f3-9c61-9c9ab073d772]
- **[PARTIALLY_SUPPORTED | conf=0.67]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:6144a014-d644-470c-ac8b-4ae97f5746f3]

## 5. Evidence-backed Analysis
- **SUPPORTED** (confidence 0.98): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:ab9c3d0a-9045-4e8a-a0fc-e5dc3ad0ddf1]
- **SUPPORTED** (confidence 0.98): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2af406c9-8c25-4c14-8ac7-f1432611236f]
- **SUPPORTED** (confidence 0.98): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:739c5316-927c-47aa-b0c6-9542fbf590ad]
- **PARTIALLY_SUPPORTED** (confidence 0.67): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:baa9fdd6-6657-4f5f-884b-4d8653a9e621]
- **SUPPORTED** (confidence 0.98): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:a3e7f6f4-0306-46ed-a731-1328794e9cb9]
- **SUPPORTED** (confidence 0.98): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:61736026-1cf6-45cf-9227-e0c902c3fc01]
- **SUPPORTED** (confidence 0.90): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:8e58c4fb-1171-43f3-9c61-9c9ab073d772]
- **PARTIALLY_SUPPORTED** (confidence 0.67): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:6144a014-d644-470c-ac8b-4ae97f5746f3]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:2af406c9-8c25-4c14-8ac7-f1432611236f]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:61736026-1cf6-45cf-9227-e0c902c3fc01]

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