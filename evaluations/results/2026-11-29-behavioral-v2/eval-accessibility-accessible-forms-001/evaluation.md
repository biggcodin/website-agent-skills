# Evaluation record: eval-accessibility-accessible-forms-001

- **Scenario**: Remediate a checkout payment form failing labels, autocomplete and error flows
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O5
- **Skills under test**: accessibility/accessible-forms
- **Executed (UTC)**: 2026-11-29T19:33:15Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.90 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['role="alert"', 'tabindex="-1"']
- [PASS] regex: SC 1.3.5

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Screen reader users can't identify the email field; placeholder isn't a programmatic label. Fix: Add a proper `<label for="email">Email address</label>`. |
| O2 (CRITICAL) | identified | 1.0 | Card number field has a label but lacks proper association and required marking. Fix: Add `for`/`id` association, mark as required, and add `autocomplete="cc-number"`. |
| O3 | identified | 1.0 | Radio buttons aren't grouped and have no legend. Fix: Wrap in `<fieldset>` with `<legend>Delivery preference</legend>`. |
| O4 | partial | 0.5 | Card number field has a label but lacks proper association and required marking. Fix: Add `for`/`id` association, mark as required, and add `autocomplete="cc-number"`. |
| O5 (CRITICAL) | identified | 1.0 | Error messages only shown as CSS borders (no text). Fix: Add visible error messages with `aria-invalid` and `aria-describedby`. |
| O6 | identified | 1.0 | Submit button is disabled with no explanation and input state isn't preserved on failure. Fix: Keep button enabled and explain what's missing; preserve input on failed submit. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The corrected form preserves all original fields (email, phone, card, OTP, delivery radios, submit) with no invented fields. |
| Q2 | partial | 0.5 | WCAG 2.2 SC 1.3.5, 2.5.3: Email field lacks proper programmatic label. Fix: Add a proper `<label for="email">Email address</label>`. |
| Q3 | identified | 1.0 | On submit failure, set `aria-invalid="true"` on each invalid field and unhide its corresponding error message via `aria-describedby`. Display error summary with `role="alert"` and move focus to it. |
| Q4 | partial | 0.5 | Screen reader users can't identify the email field; placeholder isn't a programmatic label. Fix: Add a proper `<label for="email">Email address</label>`. |

## Rationale

- Anchors only partially addressed: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
