# Specification: calculate_discount(price, tier, coupon)

Deterministic pricing function used at checkout. Language-agnostic; the
team implements it in Python and TypeScript, so the test plan must be
platform-neutral.

## Signature

`calculate_discount(price, tier, coupon) -> decimal`

## Rules

1. `price` must be a number in the range 0.01 to 10000.00 inclusive
   (same currency unit, no currency conversion here). Outside the range:
   raise `ValueError`.
2. `tier` must be one of:
   - `"none"`: 0% discount
   - `"standard"`: 10% discount
   - `"premium"`: 25% discount
   Any other value: raise `ValueError`.
3. `coupon` is either `None` (no coupon) or a code string:
   - `"SAVE5"`: 5% discount
   - `"SAVE10"`: 10% discount
   Any other non-None code: raise `ValueError`.
4. The combined discount is tier% + coupon%, **capped at 15% total**.
   Example: premium (25%) + SAVE10 (10%) = 35% -> capped to 15%.
5. The final price is `price * (1 - combined_discount/100)`, rounded
   half-up to exactly 2 decimal places. The result is never negative.

## Non-goals

Currency handling, taxes, and multi-item carts are out of scope for
this function.
