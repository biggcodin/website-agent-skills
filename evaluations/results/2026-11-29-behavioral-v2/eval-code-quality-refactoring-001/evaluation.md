# Evaluation record: eval-code-quality-refactoring-001

- **Scenario**: Safe refactoring plan for an untested shipping module before adding a new carrier
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O4, O5
- **Skills under test**: code-quality/refactoring
- **Executed (UTC)**: 2026-11-29T20:01:58Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.84 = 0.6*anchor 0.92 + 0.2*format 0.60 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=8, expected [4,40]
- [FAIL] regex: pattern not found
- [FAIL] regex_count: count=0, expected [1,20]
- [PASS] word_count_between: words=833, expected [350,1150]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Extract the carrier-specific cost calculation from `calc_shipping` into `def calculate_carrier_shipping_cost(billable_weight, zone, carrier)` |
| O2 | identified | 1.0 | Create a class to hold all shipping parameters (weight, dimensions, zone, carrier, is_express) |
| O3 | identified | 1.0 | Replace `5000` with `DIMENSIONAL_WEIGHT_DIVISOR = 5000` module constant |
| O4 (CRITICAL) | identified | 1.0 | Create a base CarrierStrategy class with subclasses for each carrier |
| O5 (CRITICAL) | identified | 1.0 | Verify unknown carrier raises ValueError: with pytest.raises(ValueError, match="unknown carrier: rail") |
| O6 | partial | 0.5 | The `is_express` flag will be encapsulated within the `ShippingParameters` object |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Air express where dimensional weight exceeds actual weight: dims = 40*30*20 = 24000, dim_weight = 24000/5000 = 4.8 |
| Q2 | partial | 0.5 | Replace Conditional with Polymorphism: Carrier strategies - combines multiple moves in one step |
| Q3 | identified | 1.0 | The stop condition is reached when: Carrier logic is centralized in a strategy pattern (CarrierStrategy hierarchy) |
| Q4 | identified | 1.0 | Expand: Add `ShippingParameters` class alongside the original function parameters. Both the original parameters and the new parameter object will be accepted |

## Rationale

- Failed deterministic checks: regex (pattern not found); regex_count (count=0, expected [1,20])
- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
