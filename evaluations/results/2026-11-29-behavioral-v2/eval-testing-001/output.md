# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:40:23Z_

---

# Test Plan: calculate_discount Function

## Scope and risks

**In scope for unit testing:**
- All discount calculation rules (tier-based, coupon-based, stacking, capping)
- Boundary value testing for price input
- Validation of tier and coupon parameters
- Rounding behavior for final price calculation
- Error handling for invalid inputs

**Riskiest behaviors (high risk):**
1. **Discount stacking and capping logic** - The rule that caps combined discounts at 15% is critical for revenue protection. Errors here could result in unintended discounts.
2. **Price boundary handling** - Values at 0.01 and 10000.00 boundaries need verification to ensure no edge case violations.
3. **Rounding behavior** - Financial calculations must round correctly to avoid penny discrepancies that could accumulate.
4. **Decimal precision** - Floating-point arithmetic could introduce precision errors in financial calculations.

## Test cases

| ID | Input (price, tier, coupon) | Expected result | Category |
|----|-----------------------------|-----------------|----------|
| TC-01 | (100.00, "none", None) | 100.00 | Happy path |
| TC-02 | (100.00, "standard", None) | 90.00 | Tier discount |
| TC-03 | (100.00, "premium", None) | 75.00 | Tier discount |
| TC-04 | (100.00, "none", "SAVE5") | 95.00 | Coupon discount |
| TC-05 | (100.00, "none", "SAVE10") | 90.00 | Coupon discount |
| TC-06 | (100.00, "standard", "SAVE5") | 85.00 | Discount stacking |
| TC-07 | (100.00, "premium", "SAVE5") | 85.00 | Discount stacking with cap |
| TC-08 | (100.00, "standard", "SAVE10") | 80.00 | Discount stacking with cap |
| TC-09 | (100.00, "premium", "SAVE10") | 85.00 | Discount stacking with cap |
| TC-10 | (0.01, "premium", "SAVE10") | 0.01 | Lower price boundary |
| TC-11 | (10000.00, "premium", "SAVE10") | 8500.00 | Upper price boundary |
| TC-12 | (0.009, "standard", None) | ValueError | Below price range |
| TC-13 | (10000.01, "standard", None) | ValueError | Above price range |
| TC-14 | (100.00, "invalid", None) | ValueError | Invalid tier |
| TC-15 | (100.00, "standard", "INVALID") | ValueError | Invalid coupon |
| TC-16 | (123.45, "standard", "SAVE5") | 117.28 | Rounding test |
| TC-17 | (99.99, "premium", "SAVE10") | 84.99 | Rounding test |
| TC-18 | (50.00, "premium", "SAVE10") | 42.50 | Mid-range with cap |
| TC-19 | (1.00, "premium", "SAVE10") | 0.85 | Low value with cap |
| TC-20 | (999.99, "none", "SAVE5") | 949.99 | High value without cap |

## Coverage rationale

**Equivalence classes covered:**
- Price: valid range (0.01-10000.00), below range, above range
- Tier: all valid options ("none", "standard", "premium"), invalid option
- Coupon: all valid options (None, "SAVE5", "SAVE10"), invalid option
- Combined discount: below cap, at cap, above cap

**Boundary values covered:**
- Price: minimum (0.01), maximum (10000.00), just below minimum (0.009), just above maximum (10000.01)
- Discount: 0%, 10%, 25%, 15% (cap), 35% (would be capped)
- Rounding: test cases that result in half-up rounding

**Decision tables:**
- All combinations of tier and coupon (3 tiers × 3 coupons = 9 combinations)
- Error cases for all invalid inputs (price, tier, coupon)

**Cases deliberately left out:**
- Testing the same case multiple times with different implementations (the function should behave identically across platforms)
- Testing with extremely large numbers that exceed typical financial precision requirements
- Testing with non-numeric price values (the spec already defines price as a number, and type validation is typically handled at a different level)
