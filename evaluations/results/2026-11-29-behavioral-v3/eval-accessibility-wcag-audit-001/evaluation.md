# Evaluation record: eval-accessibility-wcag-audit-001

- **Scenario**: Triage an audit evidence bundle into a severity-ranked WCAG 2.2 AA report
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O6
- **Skills under test**: accessibility/wcag-audit
- **Executed (UTC)**: 2026-11-29T21:34:21Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.92 = 0.6*anchor 1.00 + 0.2*format 0.60 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [FAIL] regex: pattern not found
- [FAIL] regex: pattern not found
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=72, expected [40,250]
- [PASS] contains_all: all values present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Color contrast ratio below threshold (3.1:1) | Automated scan, manual verification |
| O2 (CRITICAL) | identified | 1.0 | aria-input-field-name (automated): Needs review lead - requires manual verification of #delivery-date |
| O3 | identified | 1.0 | Lighthouse "Links do not have discernible name": Confirmed - manual pass verified cart icon lacks accessible name |
| O4 | identified | 1.0 | "Place order" button lacks visible focus indicator | Manual verification (K1) |
| O5 | identified | 1.0 | Keyboard trap: no escape mechanism | Manual verification (K2) |
| O6 (CRITICAL) | identified | 1.0 | duplicate-id-active (automated): Advisory - best practice only, not AA conformance failure |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | # | Severity | SC | Location | Finding | Evidence | Fix sketch | |
| Q2 | identified | 1.0 | Automated findings triaged and manually confirmed; manual pass carries conformance verdict |
| Q3 | identified | 1.0 | | 1 | Critical | 1.3.1 | #card-number | Form element lacks accessible label | |
| Q4 | identified | 1.0 | Manual re-verification: - Critical #1: Verify card number has label (Owner: Frontend) |

## Rationale

- Failed deterministic checks: regex (pattern not found); regex (pattern not found)
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
