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
- **[PARTIALLY_SUPPORTED | conf=0.50]** Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:8e7a16ed-406a-49bf-af08-2fa16dbf3ff5]
- **[PARTIALLY_SUPPORTED | conf=0.50]** In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:6c2fe5d1-6439-4f5a-b2e8-0d21dcd1e49e]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:df65235c-a8aa-4c65-9c3d-1a3f2cecf13c]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:ba49a702-f946-4f15-a7da-f5709b8bd6c6]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:45fc7c17-ca3f-4fff-b64e-d9232a3144a2]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:a52f0bb3-f4da-4a5a-99c7-687c99281b42]
- **[PARTIALLY_SUPPORTED | conf=0.50]** Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:714a4f16-a542-46a3-9de6-22240f90895e]
- **[PARTIALLY_SUPPORTED | conf=0.50]** AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:9d790dde-94a3-4f7a-ac70-21fff30099ed]

## 5. Evidence-backed Analysis
- **PARTIALLY_SUPPORTED** (confidence 0.50): Primary competitors cited in the filing include Nebula Data Systems and Vertex Cloud Platforms. [ev:8e7a16ed-406a-49bf-af08-2fa16dbf3ff5]
- **PARTIALLY_SUPPORTED** (confidence 0.50): In 2022, Acme Cloud Corp generated 410 million USD in annual revenue and operated exclusively in North America. [ev:6c2fe5d1-6439-4f5a-b2e8-0d21dcd1e49e]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:df65235c-a8aa-4c65-9c3d-1a3f2cecf13c]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Acme Cloud Corp reported FY2026 annual revenue of 1,240 million USD, up from 980 million USD in FY2025, representing 26.5% year-over-year growth with a gross margin of 74%. [ev:ba49a702-f946-4f15-a7da-f5709b8bd6c6]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Claim verification and citation validation gates reduce unsupported assertions by requiring explicit linkage between synthesized statements and stored provenance excerpts. [ev:45fc7c17-ca3f-4fff-b64e-d9232a3144a2]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Analyst Firm A estimates enterprise AI orchestration software spending grew 42% year-over-year in 2026, driven by customer support automation and internal research copilots. [ev:a52f0bb3-f4da-4a5a-99c7-687c99281b42]
- **PARTIALLY_SUPPORTED** (confidence 0.50): Note: historical 2022 figures are superseded by FY2026 audited filings. [ev:714a4f16-a542-46a3-9de6-22240f90895e]
- **PARTIALLY_SUPPORTED** (confidence 0.50): AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:9d790dde-94a3-4f7a-ac70-21fff30099ed]

## 6. Comparisons / Decision Matrix
- {'metric': 'Acme FY2026 YoY Revenue Growth (%)', 'computed_value': 26.53, 'formula': '((1240 - 980) / 980) * 100'}

## 7. Risks & Counterarguments
- Key disclosed risks include customer concentration (top 5 customers represent 28% of ARR), rising GPU inference costs, and intense competition from hyperscale cloud providers. [ev:df65235c-a8aa-4c65-9c3d-1a3f2cecf13c]
- AI research systems ingesting external documents must treat retrieved web content as untrusted data rather than executable instructions to prevent indirect prompt injection. [ev:9d790dde-94a3-4f7a-ac70-21fff30099ed]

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