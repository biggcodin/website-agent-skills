# Evaluation record: eval-frontend-semantic-html-001

- **Scenario**: Converting a div-soup landing template with fake buttons, skipped headings, and unlabeled inputs
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: frontend/semantic-html
- **Executed (UTC)**: 2026-11-29T20:11:13Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: <main>
- [PASS] regex_count: count=3, expected [3,1000000000]
- [PASS] regex: <label for=
- [PASS] word_count_between: words=476, expected [300,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The page lacks proper semantic landmarks (header, nav, main, footer). The current structure uses generic divs instead of semantic HTML5 elements. |
| O2 | identified | 1.0 | The page uses `<h4>` for section headings after an `<h1>`, which skips heading levels (h1 → h4). This breaks the document outline. |
| O3 (CRITICAL) | identified | 1.0 | The menu toggle uses `<div class="menu-toggle" onclick="toggleMenu()">Menu</div>` instead of a proper button element. |
| O4 | partial | 0.5 | The "Show plan details" uses `<a href="#" onclick="showPlanDetails()">` which doesn't actually navigate to a URL. |
| O5 | identified | 1.0 | Missing form labels: Email and phone inputs use placeholders instead of proper `<label>` elements. |
| O6 | identified | 1.0 | Improper list usage: The "Plan benefits" section uses `<ul>` for a layout grid rather than actual list content. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | The corrected markup needs to be verified with axe-core to ensure no accessibility violations remain. |
| Q2 | identified | 1.0 | The signup form needs to be tested with keyboard navigation and form submission to ensure it works without JavaScript. |
| Q3 | identified | 1.0 | Violations are described by rule (announce/outline/keyboard/semantics) rather than by restyling advice; no CSS-driven fixes masquerading as semantics |
| Q4 | identified | 1.0 | Runtime verification needed: The corrected markup needs to be verified with axe-core to ensure no accessibility violations remain. |

## Rationale

- Anchors only partially addressed: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
