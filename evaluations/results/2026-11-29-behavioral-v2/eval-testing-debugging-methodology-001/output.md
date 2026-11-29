# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:40:36Z_

---

## Repro
Expected: POST /checkout returns 200 with applied discount — Got: POST /checkout returns 500 with {"error": "internal_error"} — Under: checkout request with promo code WELCOME15 after the promo has been disabled in the admin panel.

Minimal deterministic steps:
1. Disable promo WELCOME15 in the admin panel
2. Add WELCOME15 to a cart
3. POST /checkout with the cart containing WELCOME15
4. Observe 500 response with NullPointerException

## Hypotheses
1. **DiscountService doesn't handle null promo lookup** (High likelihood × Very cheap to check)
   - Experiment: Add null check in DiscountService.lookup() before accessing getPercent()
   
2. **Promo cache isn't invalidated when promo is disabled** (Medium likelihood × Medium cost to check)
   - Experiment: Check if there's a caching layer in DiscountService that holds onto the promo state even after disabling

3. **Frontend and backend promo state synchronization issue** (Medium likelihood × Medium cost to check)
   - Experiment: Verify if the promo whitelist.json is being used for server-side validation

4. **Database query doesn't respect active flag** (Low likelihood × Cheap to check)
   - Experiment: Manually run the same query in the database to verify it returns null for disabled promos

5. **Race condition in promo state change** (Low likelihood × Expensive to check)
   - Experiment: Rapidly enable/disable the promo while running checkouts to see if timing affects the issue

## Five whys
1. Why did the checkout fail? 
   - Because DiscountService.lookup() threw a NullPointerException when promo WELCOME15 resolved to null.

2. Why did promo WELCOME15 resolve to null?
   - Because promoRepo.findActiveByCode() only returns active promos, and WELCOME15 was disabled in the admin panel.

3. Why was the code not handling disabled promos gracefully?
   - Because the code assumed all valid promo codes would always have an active entry in the database.

4. Why was there no validation before attempting to use the promo result?
   - Because the application didn't account for the scenario where a promo could be disabled but still referenced in carts.

5. Why was there no mechanism to prevent disabled promos from being used in checkouts?
   - Because there was no server-side validation against the current promo state, only frontend validation against a static whitelist that doesn't update when promos are disabled.

## Fix
The fix should implement server-side validation of promo state and handle disabled promos gracefully by:
1. Adding a method in DiscountService to check if a promo exists (active or not) before attempting to use it
2. Modifying CheckoutController to validate the promo state before applying discounts
3. Returning a clear error message when attempting to use a disabled promo

This beats the proposed "skip the discount" patch because:
- It addresses the root cause (lack of promo state validation) rather than masking the symptom (NPE)
- It provides clear feedback to users when they try to use an invalid/disabled promo
- It prevents inconsistent behavior where some disabled promos might work if they're still in cache
- It maintains data integrity by not silently applying incorrect discounts

## Regression test
Add a test in CheckoutControllerTest that:
1. Creates a disabled promo (WELCOME15) in the database
2. Posts a checkout request with that promo code
3. Verifies the response is 400 with a clear error message like "Promo code is no longer available"
4. Verifies no discount was applied to the order

This test should fail on current code because it will either return 500 with an internal error or incorrectly apply the discount.

## Why it wasn't caught
The bug wasn't caught because:
- There was no test case for the scenario where a user tries to use a promo code that has been disabled after being added to a cart
- The frontend promo whitelist is static and doesn't reflect server-side promo state changes
- The checkout process relied on frontend validation without proper server-side state verification
- The promo service didn't have a clear contract for handling disabled promo codes in checkout flows
