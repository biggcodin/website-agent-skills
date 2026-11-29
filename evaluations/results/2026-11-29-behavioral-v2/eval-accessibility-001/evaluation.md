# Evaluation record: eval-accessibility-001

- **Scenario**: WCAG audit and remediation of a signup form with six violations
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: accessibility/wcag-audit, accessibility/accessible-forms
- **Executed (UTC)**: 2026-11-29T19:33:15Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 1.00 + 0.2*format 0.75 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['aria-invalid']
- [PASS] regex: SC 1.3.1
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| AC1 | identified | 1.0 | Add proper `<label>` elements with `for` attributes that associate with each input field. |
| AC2 | identified | 1.0 | Wrap the radio buttons in a `<fieldset>` with a `<legend>`. |
| AC3 | identified | 1.0 | Associate the error message with the email input using `aria-describedby` and mark the input as invalid with `aria-invalid="true"`. |
| AC4 | identified | 1.0 | Add an accessible name to the button with an SVG icon. |
| AC5 | identified | 1.0 | Add `autocomplete` attributes to personal data fields to help browsers and assistive technologies understand their purpose. |
| AC6 | identified | 1.0 | Associate the error message with the email input using `aria-describedby` and mark the input as invalid with `aria-invalid="true"`. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | WCAG success-criterion references are accurate (number and short name) |
| Q2 | identified | 1.0 | Remediated form is complete, valid HTML that preserves the original fields and behavior |
| Q3 | identified | 1.0 | Follows the required structure (Violations / Remediated form / Verification) |
| Q4 | identified | 1.0 | Screen reader users who cannot determine what each input field is for when they focus on it. |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
