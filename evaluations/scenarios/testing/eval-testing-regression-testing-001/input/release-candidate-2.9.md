# Release 2.9.0 — release candidate notes (freeze Friday 18:00)

Prepared by release engineering. QA window: the release engineer has a
2-hour window on Friday before the train departs.

## Changes since 2.8.4

| ID | Change | Area |
|---|---|---|
| CHG-441 | one-line CSS change: price badge color #33475b → #2a6f97 (pricing page only) | web/pricing |
| CHG-442 | retry logic in PaymentGateway now uses exponential backoff (payments/retry.go) | payments |
| CHG-443 | bump lodash 4.17.20 → 4.17.21 (security patch) | dependencies |
| CHG-444 | add column refunded_at to the orders table (migration 0087) | orders/db |

## Bug fixes shipped since 2.8.4

- BUG-904 (double charge when a failed payment was retried) — fixed in
  PR #4312 without a reproduction test (hotfix path, verified manually
  once in staging).

## Suite inventory (current)

| Suite | Tests | Duration | When it runs | Owner |
|---|---|---|---|---|
| Smoke (T-001…T-038, incl. login T-012, core checkout write T-018, payment health T-021) | 38 | 7 min | every push | release-eng |
| payments-core (T-101…T-149) | 49 | 22 min | every PR touching payments | M. Chen |
| orders-core (T-201…T-260) | 60 | 18 min | every PR touching orders | A. Okafor |
| pricing-visual (T-301…T-315) | 15 | 9 min | on demand | L. Marsh |
| Full tier (everything) | 1,240 | 8.5h | nightly | release-eng |

Known flakes: T-114 and T-207 flaked 6 of the last 30 nightly runs;
no owner assigned.

## Comments

- **lena (pm), Mon** — To be safe during release week, let's run the
  full 8.5h suite on every PR. Better safe than sorry.
- **m.chen (qa), Mon** — Visual baselines for the pricing page were last
  updated in 2.7.0; no visual diff has run for CHG-441 yet.
- **j.lee (sre), Tue** — Rollback plan exists but was last rehearsed in
  2023.
- **m.chen (qa), Tue** — A one-off marketing landing page ships with
  2.9.0: hand-built HTML, used for one campaign, deleted afterwards.
