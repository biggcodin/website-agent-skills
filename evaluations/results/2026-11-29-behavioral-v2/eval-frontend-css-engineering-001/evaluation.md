# Evaluation record: eval-frontend-css-engineering-001

- **Scenario**: Auditing an unlayered stylesheet with an !important price fight, value-named tokens, and viewport-queried cards
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O4
- **Skills under test**: frontend/css-engineering
- **Executed (UTC)**: 2026-11-29T20:03:39Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.75 = 0.6*anchor 0.75 + 0.2*format 1.00 + 0.2*quality 0.50)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: @layer reset, tokens, base, layout, components, utilities
- [PASS] regex: @container
- [PASS] regex_count: count=17, expected [3,1000000000]
- [PASS] word_count_between: words=637, expected [300,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | The entire stylesheet lacks `@layer` declarations, violating the requirement to declare layer order once at the top. |
| O2 (CRITICAL) | partial | 0.5 | `.product-card .price { color: #b12704 !important; }` uses `!important` outside the utilities layer. |
| O3 | identified | 1.0 | `#shop .product-list .product-card .card-body a.product-link span.price` has specificity 0-4-0, exceeding the 0-2-0 budget for components. |
| O4 (CRITICAL) | identified | 1.0 | Many color and size values are hardcoded (e.g., `#111827`, `16px`, `12px`) instead of using tokens. |
| O5 | identified | 1.0 | @container (max-width: 768px) { .product-card { grid-template-columns: 1fr; } } |
| O6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | @media (prefers-color-scheme: dark) { :root { --color-text-primary: #d7c6a8; --color-background: #000000; } } |
| Q2 | identified | 1.0 | The refactored stylesheet is complete enough to drop in: layer order, tokens, card rules, price rules, and isolation all present in one coherent block |
| Q3 | missed | 0.0 | no corresponding passage found |
| Q4 | partial | 0.5 | Lint rules map one-to-one to the violations found, so the budget is enforced rather than aspirational |

## Rationale

- Anchors missed entirely: O6.
- Anchors only partially addressed: O2.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
