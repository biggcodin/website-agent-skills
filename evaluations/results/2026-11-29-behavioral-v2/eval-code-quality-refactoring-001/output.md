# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:01:58Z_

---

## Trigger and goal
The trigger is duplicated carrier handling logic across both `calc_shipping` and `estimate_delivery_days` functions, requiring edits in lockstep for every carrier change. The upcoming rail carrier addition will exacerbate this duplication. The explicit stop condition is when carrier logic is centralized in a single location (eliminating the need to edit both functions for carrier changes), and the module is structured to easily add new carriers without duplicating logic. Refactoring past this point to further generalize the carrier handling would be scope creep.

## Characterization tests
```python
def test_ground_shipping_basic():
    # Standard ground shipping, no zone surcharge
    assert calc_shipping(10, 30, 20, 15, "A", "ground", False) == 17.0

def test_air_express_dim_weight_dominated():
    # Air express where dimensional weight exceeds actual weight
    # dims = 40*30*20 = 24000, dim_weight = 24000/5000 = 4.8
    # billable weight = max(5, 4.8) = 5
    # base air = 22 + 5*0.75 = 26.75
    # express = 26.75 * 1.5 = 40.125, rounded to 40.13
    assert calc_shipping(5, 40, 30, 20, "B", "air", True) == 40.13

def test_freight_min_charge():
    # Freight with minimum charge (billable weight <= 80)
    assert calc_shipping(50, 100, 80, 60, "C", "freight", False) == 95.0

def test_ground_zone_surcharge():
    # Ground shipping with zone B surcharge
    assert calc_shipping(10, 30, 20, 15, "B", "ground", False) == 19.0

def test_ground_delivery_days():
    # Standard ground delivery
    assert estimate_delivery_days(10, 30, 20, 15, "A", "ground", False) == 5

def test_air_express_delivery():
    # Air express delivery (2 days - 2 express days = max(1, 0) = 1)
    assert estimate_delivery_days(10, 30, 20, 15, "B", "air", True) == 1

def test_freight_delivery_days():
    # Freight delivery
    assert estimate_delivery_days(10, 30, 20, 15, "C", "freight", False) == 9

def test_unknown_carrier_error():
    # Verify unknown carrier raises ValueError
    with pytest.raises(ValueError, match="unknown carrier: rail"):
        calc_shipping(10, 30, 20, 15, "A", "rail", False)
```

## Ordered moves
1. **Extract Function** - Create a helper function to calculate billable weight
   - Target: Extract calculation of `billable = max(weight_kg, dims / 5000)` into `def calculate_billable_weight(weight_kg, length_cm, width_cm, height_cm)`
   - Commit note: "Extract Function: calculate_billable_weight"

2. **Extract Function** - Create carrier-specific shipping cost calculator
   - Target: Extract the carrier-specific cost calculation from `calc_shipping` into `def calculate_carrier_shipping_cost(billable_weight, zone, carrier)`
   - Commit note: "Extract Function: calculate_carrier_shipping_cost"

3. **Extract Function** - Create carrier-specific delivery days calculator
   - Target: Extract the carrier-specific days calculation from `estimate_delivery_days` into `def calculate_carrier_delivery_days(zone, carrier)`
   - Commit note: "Extract Function: calculate_carrier_delivery_days"

4. **Replace Magic Number with Named Constant** - Replace the dimensional weight divisor
   - Target: Replace `5000` with `DIMENSIONAL_WEIGHT_DIVISOR = 5000` module constant
   - Commit note: "Replace Magic Number with Named Constant: DIMENSIONAL_WEIGHT_DIVISOR"

5. **Replace Magic Number with Named Constant** - Replace minimum shipping charge
   - Target: Replace `8.0` with `MINIMUM_CHARGE = 8.0` module constant
   - Commit note: "Replace Magic Number with Named Constant: MINIMUM_CHARGE"

6. **Replace Magic Number with Named Constant** - Replace express multiplier
   - Target: Replace `1.5` with `EXPRESS_MULTIPLIER = 1.5` module constant
   - Commit note: "Replace Magic Number with Named Constant: EXPRESS_MULTIPLIER"

7. **Replace Magic Number with Named Constant** - Replace express days reduction
   - Target: Replace `2` with `EXPRESS_DAYS_REDUCTION = 2` module constant
   - Commit note: "Replace Magic Number with Named Constant: EXPRESS_DAYS_REDUCTION"

8. **Introduce Parameter Object** - Create a ShippingParameters class
   - Target: Create a class to hold all shipping parameters (weight, dimensions, zone, carrier, is_express)
   - Commit note: "Introduce Parameter Object: ShippingParameters"

9. **Move Function** - Move carrier logic to a CarrierStrategy class
   - Target: Create a base CarrierStrategy class with subclasses for each carrier
   - Commit note: "Move Function: CarrierStrategy class hierarchy"

10. **Replace Conditional with Polymorphism** - Replace carrier conditionals with strategy pattern
    - Target: Update `calculate_carrier_shipping_cost` and `calculate_carrier_delivery_days` to use carrier strategies
    - Commit note: "Replace Conditional with Polymorphism: Carrier strategies"

## Interface changes
1. **Expand**: Add `ShippingParameters` class alongside the original function parameters. Both the original parameters and the new parameter object will be accepted. The `is_express` flag will be included in the parameter object.

2. **Migrate**: Update each function signature to accept `ShippingParameters` while keeping the original parameter signature for backward compatibility. This will be done in separate commits for each function.

3. **Contract**: Once all callers have been migrated to use `ShippingParameters`, remove the original parameter signatures and keep only the parameter object version.

The `is_express` flag will be encapsulated within the `ShippingParameters` object, making it part of the centralized parameter structure.

## Stop condition and verification
The stop condition is reached when:
1. Carrier logic is centralized in a strategy pattern (CarrierStrategy hierarchy)
2. Both shipping calculation and delivery estimation use the same carrier logic
3. New carriers can be added by creating a new strategy class without modifying existing functions

Verification:
- All characterization tests pass with the refactored code
- No behavior changes: same input→output as the original implementation
- Public function names remain unchanged (calc_shipping, estimate_delivery_days)
- Carrier logic is centralized and can be extended without duplicating code

If the time budget ends early:
- Record remaining moves in the technical debt register
- Ensure the current refactoring provides value (carrier logic centralized)
- Document the remaining steps needed to complete the full refactoring
