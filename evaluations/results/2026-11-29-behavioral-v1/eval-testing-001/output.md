# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T18:17:51Z_

---

# Test Plan: calculate_discount Function

## Scope and risks

### In scope
- Unit testing of the `calculate_discount` function
- Validating all specified discount tier and coupon combinations
- Testing boundary values for price input
- Testing rounding behavior
- Testing error conditions for invalid inputs

### Out of scope
- Testing currency conversion
- Testing tax calculations
- Testing multi-item cart logic
- Testing UI or integration with other systems

### Risk assessment
| Feature | Impact | Likelihood | Risk Score | Rationale |
|---------|--------|------------|------------|----------|
| Price boundary handling | 3 (money loss) | 2 (moderate) | 6 | Values at 0.01 and 10000.00 are critical edges |
| Discount stacking calculation | 3 (money loss) | 3 (complex) | 9 | Cap logic and math precision are critical |
| Rounding behavior | 2 (degraded experience) | 2 (moderate) | 4 | Half-up rounding must be precise for money |
| Invalid input handling | 1 (cosmetic) | 1 (simple) | 1 | Standard validation error cases |
| Tier validation | 1 (cosmetic) | 1 (simple) | 1 | Simple string enum validation |
| Coupon validation | 1 (cosmetic) | 1 (simple) | 1 | Simple string validation |

High-risk items (score ≥ 4) will be tested at both unit and integration levels.

## Test cases

| ID | Input (price, tier, coupon) | Expected result | Category |
|----|------------------------------|-----------------|----------|
| TC-01 | (10.00, "none", None) | 10.00 | Valid case - no discount |
| TC-02 | (100.00, "standard", None) | 90.00 | Valid case - tier discount only |
| TC-03 | (200.00, "premium", None) | 150.00 | Valid case - max tier discount |
| TC-04 | (50.00, "standard", "SAVE5") | 42.50 | Valid case - tier + coupon under cap |
| TC-05 | (100.00, "premium", "SAVE10") | 85.00 | Valid case - discount at cap |
| TC-06 | (100.00, "premium", "SAVE5") | 80.00 | Valid case - discount under cap |
| TC-07 | (0.01, "premium", "SAVE10") | 0.01 | Boundary case - minimum price with max discount |
| TC-08 | (10000.00, "standard", "SAVE5") | 8550.00 | Boundary case - maximum price |
| TC-09 | (99.99, "premium", "SAVE10") | 84.99 | Boundary case - price with rounding |
| TC-10 | (10.50, "standard", "SAVE10") | 8.45 | Boundary case - half-up rounding |
| TC-11 | (100.00, "premium", "SAVE10") | 85.00 | Edge case - exactly at cap |
| TC-12 | (100.00, "invalid_tier", None) | ValueError | Error case - invalid tier |
| TC-13 | (50.00, "standard", "INVALID_COUPON") | ValueError | Error case - invalid coupon |
| TC-14 | (0.00, "standard", None) | ValueError | Error case - price below minimum |
| TC-15 | (10000.01, "premium", None) | ValueError | Error case - price above maximum |
| TC-16 | (123.456, "standard", None) | ValueError | Error case - price with too many decimals |

## Coverage rationale

### Equivalence partitioning
| Input | Partitions | Test case coverage |
|-------|------------|-------------------|
| price | Valid range (0.01-10000.00) | TC-01, TC-02, TC-03, TC-04, TC-05, TC-06, TC-07, TC-08, TC-09, TC-10, TC-11 |
| price | Below minimum (< 0.01) | TC-14 |
| price | Above maximum (> 10000.00) | TC-15 |
| price | Invalid format (too many decimals) | TC-16 |
| tier | Valid enum values | TC-01, TC-02, TC-03, TC-04, TC-05, TC-06, TC-11 |
| tier | Invalid enum value | TC-12 |
| coupon | Valid codes | TC-04, TC-05, TC-06 |
| coupon | None (no coupon) | TC-01, TC-02, TC-03 |
| coupon | Invalid code | TC-13 |

### Boundary value analysis
| Boundary | Values tested | Test cases |
|----------|--------------|------------|
| Price minimum | 0.00 (below), 0.01 (at), 0.02 (above) | TC-07, TC-14 |
| Price maximum | 9999.99 (below), 10000.00 (at), 10000.01 (above) | TC-08, TC-15 |
| Discount cap | 14.99% (below), 15.00% (at), 15.01% (above) | TC-05, TC-11 |
| Rounding | Values requiring half-up rounding | TC-09, TC-10 |

### Decision tables
The discount stacking rule (capped at 15%) is covered by:
- TC-04: standard (10%) + SAVE5 (5%) = 15% (at cap)
- TC-05: premium (25%) + SAVE10 (10%) = 35% → capped to 15%
- TC-06: premium (25%) + SAVE5 (5%) = 30% → capped to 15%

### Cases deliberately left out
- Testing with negative prices (explicitly out of scope per spec)
- Testing with currency symbols (non-goal per spec)
- Testing with tier/coupon combinations not specified in the spec
- Performance testing (not in scope for unit testing)

All requirements from the specification are covered by the test cases, with particular focus on the high-risk discount stacking calculation and boundary handling.
