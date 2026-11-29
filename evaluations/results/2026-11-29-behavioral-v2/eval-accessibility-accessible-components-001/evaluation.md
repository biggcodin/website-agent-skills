# Evaluation record: eval-accessibility-accessible-components-001

- **Scenario**: Fix six ARIA and name/role/value bugs in a product page widget set
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: accessibility/accessible-components
- **Executed (UTC)**: 2026-11-29T19:31:40Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [0,3]
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=46, expected [25,150]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Missing `aria-expanded` state and `aria-controls`. Breaks programmatic state rule. |
| O2 (CRITICAL) | identified | 1.0 | Missing `role="tab"` and `role="tabpanel"`, lacks proper focus management. Breaks programmatic state rule. |
| O3 | identified | 1.0 | Uses `role="menu"` on site navigation, which is incorrect (navigation should use native links, not a menu pattern). |
| O4 | identified | 1.0 | Icon-only button lacks accessible name. Breaks name/role/value. |
| O5 | identified | 1.0 | Uses `role="presentation"` on a focusable link. Breaks presentation on focusable element rule. |
| O6 | identified | 1.0 | Uses `div` with `role="button"` instead of native button element. Breaks first rule of ARIA. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Native button element preferred. Uses `role="presentation"` on a focusable link. Breaks presentation on focusable element rule. |
| Q2 | partial | 0.5 | Missing `tabindex` management on tabs: Roving tabindex needed for composite widget |
| Q3 | identified | 1.0 | Left/Right arrow: Moves between tabs. Home: Moves to first tab. End: Moves to last tab. |
| Q4 | partial | 0.5 | Icon-only button lacks accessible name. Breaks name/role/value. |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
