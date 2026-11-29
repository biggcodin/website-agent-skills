# Behavioral evaluation run summary

- **Run ID**: `2026-11-29-behavioral-v2`
- **Executed (UTC)**: 2026-11-29T19:33:15Z (per-scenario exact times in each record.json)
- **Model**: glm-4-plus via adapter `python3 evaluations/harness/adapters/zai_cli.py`
- **Model identity source**: model name as reported by the adapter response
- **Harness**: evaluations/harness/run_evaluation.py (sha256 03584ccda8c95889...)
- **Judge adapter**: node evaluations/harness/adapters/zai_model.mjs
- **Independence**: this pipeline is fully independent of scripts/validate_skills.py (structural validation).
- **Thresholds**: Pass >= 0.85 AND no critical failure, Partial >= 0.5, Fail < 0.5; critical gates: any failed critical format check or >=2 missed critical anchors force Fail, one missed critical anchor caps Pass to Partial (see RUBRIC.md v2).

| Scenario | Domain | Variant | Anchors | Format | Quality | Overall | Status |
|---|---|---|---|---|---|---|---|
| eval-accessibility-001 | accessibility | baseline | 1.00 | 0.75 | 1.00 | 0.95 | **Pass** |
| eval-accessibility-accessibility-testing-001 | accessibility | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-accessibility-accessible-components-001 | accessibility | baseline | 1.00 | 1.00 | 0.75 | 0.95 | **Pass** |
| eval-accessibility-accessible-forms-001 | accessibility | baseline | 0.92 | 1.00 | 0.75 | 0.90 | **Pass** |
| eval-accessibility-accessible-html-001 | accessibility | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-accessibility-keyboard-screen-reader-001 | accessibility | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-accessibility-wcag-audit-001 | accessibility | baseline | 0.92 | 0.80 | 0.88 | 0.89 | **Pass** |
| eval-accessibility-wcag-audit-H01 | accessibility | edge-case | 1.00 | 0.80 | 1.00 | 0.96 | **Fail** |
| eval-aeo-001 | aeo | baseline | 0.50 | 0.75 | 0.88 | 0.62 | **Partial** |
| eval-aeo-aeo-content-001 | aeo | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Pass** |
| eval-aeo-aeo-structured-data-001 | aeo | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Pass** |
| eval-aeo-featured-snippets-001 | aeo | baseline | 0.83 | 0.80 | 1.00 | 0.86 | **Fail** |
| eval-aeo-featured-snippets-H01 | aeo | misleading-input | 1.00 | 0.80 | 1.00 | 0.96 | **Fail** |
| eval-agent-engineering-001 | agent-engineering | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-agent-engineering-agent-evaluation-001 | agent-engineering | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-agent-engineering-agent-workflow-design-001 | agent-engineering | baseline | 0.92 | 1.00 | 0.75 | 0.90 | **Pass** |
| eval-agent-engineering-context-management-001 | agent-engineering | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-agent-engineering-error-recovery-001 | agent-engineering | baseline | 0.83 | 1.00 | 1.00 | 0.90 | **Partial** |
| eval-agent-engineering-prompt-engineering-001 | agent-engineering | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-agent-engineering-prompt-engineering-H01 | agent-engineering | conflicting-requirements | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-agent-engineering-skill-selection-001 | agent-engineering | baseline | 0.92 | 1.00 | 1.00 | 0.95 | **Pass** |
| eval-agent-engineering-task-planning-001 | agent-engineering | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Pass** |
| eval-agent-engineering-tool-orchestration-001 | agent-engineering | baseline | 0.75 | 1.00 | 0.88 | 0.82 | **Partial** |
| eval-code-quality-001 | code-quality | baseline | 0.90 | 1.00 | 1.00 | 0.94 | **Pass** |
| eval-code-quality-clean-code-001 | code-quality | baseline | 1.00 | 0.80 | 0.88 | 0.94 | **Fail** |
| eval-code-quality-code-review-001 | code-quality | baseline | 0.58 | 0.80 | 0.75 | 0.66 | **Fail** |
| eval-code-quality-dependency-analysis-001 | code-quality | baseline | 1.00 | 0.80 | 0.88 | 0.94 | **Pass** |
| eval-code-quality-design-patterns-001 | code-quality | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-code-quality-documentation-practices-001 | code-quality | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-code-quality-refactoring-001 | code-quality | baseline | 0.92 | 0.60 | 0.88 | 0.84 | **Partial** |
| eval-code-quality-refactoring-H01 | code-quality | edge-case | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-code-quality-software-architecture-001 | code-quality | baseline | 0.90 | 1.00 | 1.00 | 0.94 | **Pass** |
| eval-code-quality-technical-debt-001 | code-quality | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-frontend-001 | frontend | baseline | 0.83 | 0.75 | 1.00 | 0.85 | **Pass** |
| eval-frontend-component-architecture-001 | frontend | baseline | 0.83 | 0.80 | 0.62 | 0.79 | **Fail** |
| eval-frontend-css-engineering-001 | frontend | baseline | 0.75 | 1.00 | 0.50 | 0.75 | **Partial** |
| eval-frontend-frontend-architecture-001 | frontend | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-frontend-frontend-debugging-001 | frontend | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-frontend-frontend-debugging-H01 | frontend | misleading-input | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-frontend-frontend-testing-001 | frontend | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-frontend-semantic-html-001 | frontend | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-frontend-state-management-001 | frontend | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-frontend-typescript-practices-001 | frontend | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-geo-001 | geo | baseline | 0.80 | 1.00 | 1.00 | 0.88 | **Pass** |
| eval-geo-geo-content-001 | geo | baseline | 0.67 | 1.00 | 0.88 | 0.78 | **Partial** |
| eval-geo-geo-content-H01 | geo | ambiguous | 1.00 | 1.00 | 0.62 | 0.93 | **Pass** |
| eval-geo-geo-foundations-001 | geo | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-geo-geo-monitoring-001 | geo | baseline | 1.00 | 0.60 | 0.88 | 0.90 | **Fail** |
| eval-geo-geo-technical-001 | geo | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-performance-001 | performance | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-performance-asset-optimization-001 | performance | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-performance-caching-strategies-001 | performance | baseline | 0.92 | 0.80 | 1.00 | 0.91 | **Pass** |
| eval-performance-core-web-vitals-001 | performance | baseline | 0.83 | 0.80 | 0.75 | 0.81 | **Partial** |
| eval-performance-core-web-vitals-H01 | performance | conflicting-requirements | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-performance-rendering-performance-001 | performance | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-performance-web-performance-analysis-001 | performance | baseline | 1.00 | 0.60 | 1.00 | 0.92 | **Pass** |
| eval-security-001 | security | baseline | 0.70 | 1.00 | 1.00 | 0.82 | **Partial** |
| eval-security-agent-security-001 | security | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-security-api-security-001 | security | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-security-authn-authz-001 | security | baseline | 0.92 | 0.80 | 1.00 | 0.91 | **Pass** |
| eval-security-privacy-engineering-001 | security | baseline | 0.83 | 1.00 | 0.75 | 0.85 | **Pass** |
| eval-security-secrets-management-001 | security | baseline | 0.92 | 0.80 | 1.00 | 0.91 | **Fail** |
| eval-security-secrets-management-H01 | security | incomplete-input | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-security-secure-code-review-001 | security | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-security-secure-coding-001 | security | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-security-security-architecture-review-001 | security | baseline | 0.75 | 1.00 | 0.88 | 0.82 | **Partial** |
| eval-security-security-headers-001 | security | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-security-supply-chain-security-001 | security | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-security-threat-modeling-001 | security | baseline | 0.60 | 1.00 | 1.00 | 0.76 | **Partial** |
| eval-security-vulnerability-assessment-001 | security | baseline | 0.83 | 1.00 | 1.00 | 0.90 | **Partial** |
| eval-security-web-vulnerabilities-001 | security | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-security-web-vulnerabilities-H01 | security | edge-case | 0.80 | 0.80 | 1.00 | 0.84 | **Partial** |
| eval-seo-001 | seo | baseline | 0.90 | 0.80 | 1.00 | 0.90 | **Pass** |
| eval-seo-content-optimization-001 | seo | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-seo-crawl-index-management-001 | seo | baseline | 0.92 | 1.00 | 0.75 | 0.90 | **Pass** |
| eval-seo-keyword-research-001 | seo | baseline | 0.50 | 1.00 | 0.88 | 0.68 | **Partial** |
| eval-seo-on-page-seo-001 | seo | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-seo-on-page-seo-H01 | seo | incomplete-input | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-seo-seo-audit-001 | seo | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Partial** |
| eval-seo-structured-data-001 | seo | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-seo-technical-seo-001 | seo | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-testing-001 | testing | baseline | 0.90 | 1.00 | 1.00 | 0.94 | **Pass** |
| eval-testing-debugging-methodology-001 | testing | baseline | 0.92 | 1.00 | 1.00 | 0.95 | **Pass** |
| eval-testing-debugging-methodology-H01 | testing | incomplete-input | 0.75 | 1.00 | 1.00 | 0.85 | **Partial** |
| eval-testing-e2e-testing-001 | testing | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-testing-qa-process-001 | testing | baseline | 1.00 | 0.80 | 0.88 | 0.94 | **Pass** |
| eval-testing-regression-testing-001 | testing | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-testing-test-planning-001 | testing | baseline | 0.92 | 0.80 | 0.88 | 0.89 | **Pass** |
| eval-testing-unit-integration-testing-001 | testing | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Fail** |
| eval-ui-ux-001 | ui-ux | baseline | 0.67 | 1.00 | 0.88 | 0.78 | **Partial** |
| eval-ui-ux-color-systems-001 | ui-ux | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-ui-ux-conversion-design-001 | ui-ux | baseline | 0.83 | 1.00 | 1.00 | 0.90 | **Pass** |
| eval-ui-ux-dashboard-design-001 | ui-ux | baseline | 1.00 | 0.80 | 1.00 | 0.96 | **Pass** |
| eval-ui-ux-dashboard-design-H01 | ui-ux | ambiguous | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-ui-ux-design-systems-001 | ui-ux | baseline | 1.00 | 1.00 | 0.88 | 0.97 | **Pass** |
| eval-ui-ux-interaction-design-001 | ui-ux | baseline | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-ui-ux-landing-page-design-001 | ui-ux | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Pass** |
| eval-ui-ux-responsive-design-001 | ui-ux | baseline | 0.83 | 1.00 | 0.88 | 0.88 | **Pass** |
| eval-ui-ux-responsive-design-H01 | ui-ux | conflicting-requirements | 1.00 | 1.00 | 1.00 | 1.00 | **Pass** |
| eval-ui-ux-typography-systems-001 | ui-ux | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-ui-ux-ui-ux-critique-001 | ui-ux | baseline | 0.92 | 0.80 | 1.00 | 0.91 | **Pass** |
| eval-ui-ux-user-journey-mapping-001 | ui-ux | baseline | 0.92 | 1.00 | 0.88 | 0.93 | **Pass** |
| eval-ui-ux-ux-research-001 | ui-ux | baseline | 0.92 | 1.00 | 0.75 | 0.90 | **Pass** |
| eval-ui-ux-visual-hierarchy-001 | ui-ux | baseline | 0.92 | 0.80 | 0.75 | 0.86 | **Pass** |

## Honesty notes

- Candidate outputs were generated by real model calls and are stored verbatim under each scenario folder (`output.md`).
- Anchor and quality verdicts come from an LLM judge with mandatory verbatim evidence quotes; raw judge responses are stored (`judge-raw.md`) so a human can audit every score.
- Format checks are deterministic and executed by this harness (no model involved).
- Scoring is documented in evaluations/RUBRIC.md. LLM outputs are not fully deterministic, so re-runs may differ slightly; inputs, prompts, and skill-content hashes are recorded for reproducibility.
- The z-ai CLI adapter does not expose temperature controls; requested vs. applied temperature is recorded per record.json.
