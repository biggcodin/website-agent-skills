# Evaluation record: eval-accessibility-keyboard-screen-reader-001

- **Scenario**: Fix six keyboard and screen reader bugs from a manual QA bug list
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: accessibility/keyboard-screen-reader
- **Executed (UTC)**: 2026-11-29T19:33:36Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['keydown', 'focus()']
- [PASS] regex: Escape
- [PASS] regex: skip link
- [PASS] word_count_between: words=161, expected [40,200]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Replace global focus reset with visible focus indicators: /* Replace with: */ :focus-visible { outline: 3px solid #b45309; outline-offset: 2px; } |
| O2 (CRITICAL) | identified | 1.0 | Implement focus trap for dialog: if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); } else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); } |
| O3 (CRITICAL) | identified | 1.0 | Add persistent live region: <div id="settings-status" role="status" aria-live="polite" style="visibility: hidden;"></div> |
| O4 | identified | 1.0 | Add accessible name to preview button: <button type="button" class="icon-btn preview" aria-label="Preview changes"> |
| O5 | identified | 1.0 | Remove custom tabindex values and adjust sticky toolbar: /* Remove tabindex attributes from quick link tiles */ <div class="quick-link">Link 1</div> |
| O6 | identified | 1.0 | Add skip link as first focusable element: <a href="#main-settings" class="skip-link">Skip to main settings</a> |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every logged bug is addressed exactly as reported: BUG-311 through BUG-316 each have specific findings and corresponding fixes. |
| Q2 | identified | 1.0 | Fixes use the skill's canonical solutions: :focus-visible not bare outline removal, trap + restore or native dialog, persistent status region replaced in place, skip link first. |
| Q3 | partial | 0.5 | Re-test plan is executable keyboard-only: 'Reload page, press Tab from address bar - first stop must be skip link, activate it, focus moves to #main-settings' |
| Q4 | identified | 1.0 | SC mapping is correct per bug: 'BUG-311: No visible focus indicators in settings area violates WCAG 2.2 SC 2.4.7 (Focus Visible)' |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
