# Evaluation record: eval-seo-001

- **Scenario**: On-page optimization of a weak blog draft with keyword stuffing
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: seo/on-page-seo, seo/content-optimization
- **Executed (UTC)**: 2026-11-29T20:30:41Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.90 = 0.6*anchor 0.90 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [FAIL] line_length_between: length=39, expected [50,60]
- [PASS] line_length_between: length=152, expected [140,160]
- [PASS] regex_count: count=1, expected [1,1]
- [PASS] regex_count: count=3, expected [2,8]
- [PASS] regex_count: count=0, expected [0,2]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Title: Finding the Right Running Shoes for You |
| O2 | identified | 1.0 | Meta description: Learn how to choose the perfect running shoes based on your foot shape |
| O3 | identified | 1.0 | ## Understanding Your Running Requirements ## Recommended Running Shoe Models |
| O4 | identified | 1.0 | The right running shoes depend on your unique foot shape and running gait. |
| O5 | partial | 0.5 | As someone who has been selling running gear for eleven years, I often get asked |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The most important thing I've learned is that the most expensive shoes aren't always the best choice. |
| Q2 | identified | 1.0 | The right running shoes depend on your unique foot shape and running gait. |
| Q3 | identified | 1.0 | Title: Finding the Right Running Shoes for You Meta description: Learn how to choose the perfect |
| Q4 | identified | 1.0 | Learn how to choose the perfect running shoes based on your foot shape, gait, and weekly mileage. |

## Rationale

- Failed deterministic checks: line_length_between (length=39, expected [50,60])
- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
