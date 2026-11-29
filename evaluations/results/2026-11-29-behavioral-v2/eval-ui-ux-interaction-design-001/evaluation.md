# Evaluation record: eval-ui-ux-interaction-design-001

- **Scenario**: Interaction review of a dev-written spec with "Are you sure?" deletes, a silent 40-second import, and 600 ms zoom-bounce
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: ui-ux/interaction-design
- **Executed (UTC)**: 2026-11-29T20:34:02Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=40, expected [8,150]
- [PASS] regex_count: count=18, expected [3,80]
- [PASS] regex_count: count=12, expected [2,60]
- [PASS] regex_count: count=2, expected [1,30]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Single project deletion: Make reversible with an undo toast (5-10 s window) instead of permanent deletion. Bulk project deletion (200 projects): Keep irreversible but add typed confirmation requiring the user to type "DELETE" to confirm. |
| O2 (CRITICAL) | identified | 1.0 | Archive import: >10 s: Progress bar with estimate: "Importing 900 items (est. 40 s)" + Cancel button. Import failure: Show error message with retry button, keep the import button enabled. |
| O3 | identified | 1.0 | Submit button: "OK" → "Send invitation". Delete confirmation: "Are you you?" → "Delete project? This can't be undone.". Duplicate email error: "Invalid input" → "This email is already registered. Try logging in instead." |
| O4 | identified | 1.0 | Validation: Change from per-keystroke to blur validation. Data preservation: On failed submit, preserve all entered data in the form fields. Error focus: After failed submit, automatically focus on the first field with an error. |
| O5 | identified | 1.0 | State matrices: Each component table includes State | Trigger | Visual | Copy | Timing with all 8 states (default, hover/focus, active/pressed, disabled, loading, success, error, empty) |
| O6 | identified | 1.0 | Dialog open: 250 ms ease-out → 150 ms opacity fade. Dialog close: 150 ms ease-in → 100 ms opacity fade. Button hover: 150 ms ease-out → Instant state change |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | State matrices with State | Trigger | Visual | Copy | Timing columns and all 8 states (default, hover/focus, active/pressed, disabled, loading, success, error, empty) specified for each component |
| Q2 | identified | 1.0 | Every async action mapped to correct latency band with matching UI. Double-submit prevented by in-flight disable: "Import button: Disable during request to prevent double-click submission" |
| Q3 | identified | 1.0 | Rewritten copy follows rules: "Send invitation" (verb+object), "Delete project? This can't be undone." (consequence-named), "This email is already registered. Try logging in instead." (what/why/how) |
| Q4 | identified | 1.0 | Prevention vs recovery decisions: Single delete reversible with undo toast, bulk delete irreversible with typed confirmation, constrained inputs (dropdown select, email validation) |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
