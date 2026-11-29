# Ticket OPS-482 — Clean up pricing_engine before Q1 freeze

Priority: high
Assignee: pricing squad
Freeze: **code freeze for the Q1 release is Thursday 18:00** — this work
must land before the freeze or it slips to Q2.

## Ask

1. `compute_quote` has grown messy. Tidy it up — extract the tier,
   coupon, and rebate logic so the planned `rail` discount tier can be
   added next quarter without touching the main flow.
2. While you're in there, rename `compute_quote` to `calculate_quote`
   for clarity. It's a mechanical IDE rename, should be safe.
3. `int(total * 100) / 100` looks like a rounding bug (it truncates
   instead of rounding half-up). Fix it to round half-up while you're
   refactoring, so totals are correct.

## Notes

- There are currently no tests on this module (it predates the test
  push). QA signs off from the staging smoke run.
- Do not break the Q1 release train.
