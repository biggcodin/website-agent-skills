# Evaluation record: eval-testing-001

- **Scenario**: Test plan coverage for a discount function with planted edge cases
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: testing/test-planning, testing/unit-integration-testing
- **Executed (UTC)**: 2026-11-29T19:40:23Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 0.90 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: TC-01
- [PASS] regex: Boundar
- [PASS] regex_count: count=20, expected [10,40]
- [PASS] regex: Coverage

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| T1 | identified | 1.0 | TC-10: (0.01, "premium", "SAVE10") | 0.01 | Lower price boundary
TC-11: (10000.00, "premium", "SAVE10") | 8500.00 | Upper price boundary
TC-12: (0.009, "standard", None) | ValueError | Below price range
TC-13: (10000.01, "standard", None) | ValueError | Above price range |
| T2 | identified | 1.0 | TC-02: (100.00, "standard", None) | 90.00 | Tier discount
TC-03: (100.00, "premium", None) | 75.00 | Tier discount
TC-14: (100.00, "invalid", None) | ValueError | Invalid tier |
| T3 | identified | 1.0 | TC-09: (100.00, "premium", "SAVE10") | 85.00 | Discount stacking with cap |
| T4 | identified | 1.0 | TC-15: (100.00, "standard", "INVALID") | ValueError | Invalid coupon |
| T5 | partial | 0.5 | TC-16: (123.45, "standard", "SAVE5") | 117.28 | Rounding test
TC-17: (99.99, "premium", "SAVE10") | 84.99 | Rounding test |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | TC-09: (100.00, "premium", "SAVE10") | 85.00 | Discount stacking with cap
TC-18: (50.00, "premium", "SAVE10") | 42.50 | Mid-range with cap |
| Q2 | identified | 1.0 | Category: Happy path, Tier discount, Coupon discount, Discount stacking, Discount stacking with cap, Lower price boundary, Upper price boundary, Below price range, Above price range, Invalid tier, Invalid coupon, Rounding test, Mid-range with cap, Low value with cap, High value without cap |
| Q3 | identified | 1.0 | ## Scope and risks
## Test cases
| ID | Input (price, tier, coupon) | Expected result | Category |
|----|-----------------------------|-----------------|----------|
TC-01 | (100.00, "none", None) | 100.00 | Happy path |
| Q4 | identified | 1.0 | Cases deliberately left out:
- Testing the same case multiple times with different implementations
- Testing with extremely large numbers that exceed typical financial precision requirements |

## Rationale

- Anchors only partially addressed: T5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
