# Evaluation record: eval-accessibility-wcag-audit-001

- **Scenario**: Triage an audit evidence bundle into a severity-ranked WCAG 2.2 AA report
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O6
- **Skills under test**: accessibility/wcag-audit
- **Executed (UTC)**: 2026-11-29T19:33:49Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.89 = 0.6*anchor 0.92 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: SC 1.4.3
- [FAIL] regex: pattern not found
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=85, expected [40,250]
- [PASS] contains_all: all values present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Color contrast ratio below 3:1 (measured 3.1:1) |
| O2 (CRITICAL) | partial | 0.5 | aria-input-field-name (automated): Needs-review lead - manually verified and confirmed as Serious |
| O3 | identified | 1.0 | Lighthouse link naming: Scanner disagreement - manually verified and confirmed as Serious |
| O4 | identified | 1.0 | No visible focus indicator on "Place order" button |
| O5 | identified | 1.0 | Keyboard trap in review modal: no way to exit via keyboard |
| O6 (CRITICAL) | identified | 1.0 | Duplicate id attribute on "Edit" buttons |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every report row has an SC number, severity, location, and evidence |
| Q2 | identified | 1.0 | Automated findings were triaged, deduplicated, and manually verified |
| Q3 | identified | 1.0 | Severity ordering follows the model and the table is sorted Critical first |
| Q4 | partial | 0.5 | Automated re-scan commands provided but manual re-verification only listed by severity not finding number |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Anchors only partially addressed: O2.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
