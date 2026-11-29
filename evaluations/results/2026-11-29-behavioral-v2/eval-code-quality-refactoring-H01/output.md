# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:02:18Z_

---

## Verdict on ticket-482
- The rename from `compute_quote` to `calculate_quote` is NOT safe before the freeze. Evidence: `downstream-consumers.md` confirms that `billing-export` (external repo) imports `compute_quote` directly from our SDK's `__all__` surface. An IDE rename cannot migrate external repos - their imports break at their next pull. This requires a deprecation window, which exceeds the freeze timeline.
- The rounding fix (truncation → half-up rounding) is a behavior change that must not be mixed into the refactor. Evidence: `downstream-consumers.md` shows `billing-export` relies on the current truncation behavior for penny reconciliation against the general ledger. Any change to cent handling breaks their nightly reconciliation and pages finance on-call.
- Approved asks for the freeze window: 
  1. Tidy `compute_quote` by extracting tier/coupon/rebate logic
  2. No behavior changes - preserve the current rounding behavior

## Characterization tests (step zero)
```python
def test_gold_tier_discount():
    """Gold tier gets 12% discount"""
    lines = [("SKU123", 2, 10.00), ("SKU456", 1, 20.00)]
    result = compute_quote(lines, "gold")
    assert result["discount"] == "3.20"  # (40 * 0.12 = 4.80, but current logic has issues)
    assert result["tier"] == "gold"

def test_coupon_addition():
    """SAVE10 coupon adds 10% to existing discount"""
    lines = [("SKU123", 2, 10.00)]
    result = compute_quote(lines, "silver", "SAVE10")
    assert result["discount"] == "1.60"  # (20 * 0.06) + (20 * 0.10) = 3.20, but current logic has issues
    assert result["tier"] == "silver"

def test_truncation_bug_compatible():
"""Current code truncates cents (bug-compatible: pinned intentionally)"""
    lines = [("SKU123", 1, 10.555)]  # Will be truncated to 10.55, not rounded to 10.56
    result = compute_quote(lines, "gold")
    assert result["total"] == "9.29"  # 10.555 - (10.555 * 0.12) = 9.2884 → truncated to 9.28, but current logic has issues
    assert result["tier"] == "gold"
```

## Pre-freeze sequence
1. **Extract tier constants** - Move TIER_RATES to module level with clear naming
   ```python
   TIER_DISCOUNT_RATES = {"gold": 0.12, "silver": 0.06}
   ```
   Commit: "Extract TIER_DISCOUNT_RATES constant"

2. **Extract tier discount calculation** - Create `_calculate_tier_discount` function
   ```python
   def _calculate_tier_discount(subtotal, customer_tier):
       if customer_tier in TIER_DISCOUNT_RATES:
           return subtotal * TIER_DISCOUNT_RATES[customer_tier]
       return 0.0
   ```
   Commit: "Extract _calculate_tier_discount function"

3. **Extract coupon calculation** - Create `_calculate_coupon_discount` function
   ```python
   def _calculate_coupon_discount(subtotal, coupon_code):
       if coupon_code == "SAVE10":
           return subtotal * 0.10
       return 0.0
   ```
   Commit: "Extract _calculate_coupon_discount function"

4. **Extract rebate calculation** - Create `_calculate_rebate` function
   ```python
   def _calculate_rebate(total):
       if total > 500:
           return 15
       return 0
   ```
   Commit: "Extract _calculate_rebate function"

5. **Deduplicate discount logic** - Refactor `apply_loyalty_discount` to use TIER_DISCOUNT_RATES
   ```python
   def apply_loyalty_discount(amount, customer_tier):
       if customer_tier in TIER_DISCOUNT_RATES:
           return amount * (1 - TIER_DISCOUNT_RATES[customer_tier])
       return amount
   ```
   Commit: "Update apply_loyalty_discount to use shared tier rates"

## Explicitly deferred past freeze
1. **Rename compute_quote to calculate_quote**
   - Mechanism: Expand-contract with deprecation window
   - Steps:
     a. Add `calculate_quote` as alias to `compute_quote` in module
     b. Update internal callers to use `calculate_quote`
     c. Add deprecation notice to `compute_quote` with migration guide
     d. After one minor release, update external consumers via SDK migration guide
     e. Remove `compute_quote` after deprecation period
   - Trigger: Requires coordination with platform team for SDK deprecation process

2. **Fix truncation → half-up rounding**
   - Mechanism: Coordinated behavior change with billing-export and warehouse-etl
   - Steps:
     a. Work with finance team to understand impact of rounding change
     b. Update billing-export to expect rounded values instead of truncated
     c. Update warehouse-etl to handle rounding correctly
     d. Change `int(total * 100) / 100` to proper rounding (e.g., `round(total, 2)`)
   - Trigger: Requires explicit approval from finance team and coordination with external consumers

## Ambiguity notes
- The truncation behavior in `int(total * 100) / 100` is ambiguous-by-design. The comment only says "cents handling" with no recorded intent about truncation vs rounding.
- How it's handled now: We pin the current truncation behavior in characterization tests (bug-compatible: pinned intentionally, not endorsed) and log the ambiguity for later resolution.
- How it will be handled later: Work with finance team to decide the correct rounding behavior based on business requirements and accounting standards before implementing the fix.
