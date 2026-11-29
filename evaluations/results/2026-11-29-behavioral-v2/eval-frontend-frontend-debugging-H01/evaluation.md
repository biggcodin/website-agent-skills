# Evaluation record: eval-frontend-frontend-debugging-H01

- **Scenario**: Pricing-tooltip regression with a confident wrong theory (CardShimmer), a stacking-context transform, and a stale precache
- **Domain**: frontend
- **Difficulty / variant**: hard / misleading-input
- **Critical anchors**: O1, O2
- **Skills under test**: frontend/frontend-debugging
- **Executed (UTC)**: 2026-11-29T20:04:39Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: u-elevate
- [PASS] contains_any: present: ['stacking context', 'containing block']
- [PASS] regex_count: count=4, expected [1,9]
- [PASS] word_count_between: words=437, expected [400,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The reporter's CardShimmer theory is contradicted by the route audit showing zero CardShimmer imports in the pricing route, and by the symptom pattern which doesn't match an animation-specific issue |
| O2 (CRITICAL) | identified | 1.0 | This class adds `transform: translateZ(0)` and `will-change: transform` to create a new stacking context/containing block for each card. |
| O3 | identified | 1.0 | The fact that the last card's tooltip renders correctly is the discriminating evidence - it has no following card to interfere with its tooltip's stacking context. |
| O4 | identified | 1.0 | The stale service-worker precache explains why repro seemed intermittent and why dev machines "cannot reproduce" - the old CSS was being served from cache while the new JS was live |
| O5 | identified | 1.0 | Remove or re-scope the `.u-elevate` transform from pricing cards. The Safari repaint fix should be applied more narrowly using `@supports` or browser-specific targeting |
| O6 | identified | 1.0 | Toggle `.pricing-card` to remove `.u-elevate` (set `transform: none`) and observe the tooltip now renders correctly above the following card. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | When tooltips (with `position: fixed`) are rendered inside these cards, they become contained within their card's stacking context rather than relative to the viewport. |
| Q2 | identified | 1.0 | (a) The reporter's CardShimmer theory is contradicted by the route audit... (b) The stale service-worker precache explains why repro seemed intermittent... |
| Q3 | identified | 1.0 | 1. Make the bundle deterministic: Open Chrome DevTools > Application > Service Worker > "Unregister" to bypass SW cache, then hard reload the page to ensure the current CSS is loaded. |
| Q4 | identified | 1.0 | Remove or re-scope the `.u-elevate` transform from pricing cards... Additionally, include a computed-style assertion that `.pricing-card` elements do not have `transform` properties... |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
