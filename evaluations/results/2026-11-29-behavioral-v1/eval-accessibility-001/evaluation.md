# Evaluation record: eval-accessibility-001

- **Scenario**: WCAG audit and remediation of a signup form with six violations
- **Domain**: accessibility
- **Skills under test**: accessibility/wcag-audit, accessibility/accessible-forms
- **Executed (UTC)**: 2026-11-29T18:15:42Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.90 = 0.6*anchor 1.00 + 0.2*format 0.50 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] contains_any: none present
- [PASS] regex: SC 1.3.1
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| AC1 | identified | 1.0 | **Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
``` |
| AC2 | identified | 1.0 | <fieldset class="plan">
    <legend>Select your plan</legend> |
| AC3 | identified | 1.0 | **Offending markup:**
```html
<p class="error" style="color:#c0392b">Invalid email</p>
``` |
| AC4 | identified | 1.0 | **Offending markup:**
```html
<button type="submit"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
``` |
| AC5 | identified | 1.0 | Fix:** Add `autocomplete` attributes to identify the purpose of each input field. |
| AC6 | identified | 1.0 | Fix:** Associate error messages with their respective fields using `aria-describedby` and ensure errors are programmatically announced. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | WCAG success-criterion references are accurate (number and short name) |
| Q2 | identified | 1.0 | ```html
<form action="/signup" method="post" novalidate>
  <div class="form-group">
    <label for="full-name">Full name</label>
    <input type="text" id="full-name" name="full" autocomplete="name" required>
  </div>
  
  <div class="form-group">
    <label for="email">Email</label>
    <input type |
| Q3 | identified | 1.0 | ## Violations

### SC 1.3.1 Info and Relationships

## Remediated form

## Verification |
| Q4 | identified | 1.0 | **Who is affected:** Screen reader users who cannot associate placeholder text with form fields. |

## Rationale

- Failed deterministic checks: contains_any (none present); regex (pattern not found)
