# Feature spec — Self-serve plan upgrade (release 2.9)

## Overview

Users can upgrade their subscription plan without contacting support.
Plans: Starter ($29/mo), Growth ($79/mo), Scale ($199/mo). Annual price
= 10× the monthly price. A 30-day monthly cycle is assumed throughout.

## Requirements

### R1 — Upgrade entry point
Any user in trialing, active, or past_due state can open the Upgrade
dialog, pick a higher tier, and confirm. The upgrade takes effect
immediately after confirmation.

### R2 — Proration and promo rules
- If the source subscription is past_due, the upgrade is blocked until
  the open invoice is paid (error `upgrade_blocked_past_due`),
  regardless of target cycle or promo.
- If the source is trialing, no credit is issued; the new cycle starts
  at the moment of upgrade. Promo `WELCOME10` may be applied and
  discounts the first invoice by 10%.
- If the source is active on a monthly cycle, a proration credit is
  issued for the unused days: credit = (unused_days / 30) × source
  monthly price. If the user upgrades in the last 3 days of a monthly
  cycle, no credit is issued.
- If the source is active on an annual cycle, the credit is the unused
  whole months × the source monthly price.
- `WELCOME10` is rejected with `promo_not_eligible` when the source
  state is active or past_due.

### R3 — Seat count
The upgrade dialog takes a seat count: an integer 1..500. Values outside
the range are rejected with `seats_out_of_range`; non-integer input is
rejected with `seats_not_integer`. Price = tier price × seats.

### R4 — Subscription state machine
States: trialing, active, past_due, canceled.
Transitions in scope for this release:
1. trialing → active (trial ends or upgrade confirmed)
2. trialing → canceled
3. active → past_due (payment failure)
4. past_due → active (invoice paid)
5. active → canceled
6. canceled → active (resubscribe)
7. past_due → canceled (grace period ends)

### R5 — Out of scope
Downgrade flow is out of scope; it ships in 3.1.

### R6 — Out of scope
Billing webhook handling is out of scope for this release; it is
handled by the billing service team.

## Integrations

- `StripeBridge` client (checkout session creation, invoice fetch).
- `subscriptions` table (PostgreSQL).

## Constraints

- Release window: 6 working days of QA capacity.
- A staging environment with sandbox billing is available.
- Stakeholder expectation from the product review: QA can sign off when
  the upgrade journey "looks good in staging".
