# Debt candidate sweep — storefront team (2026-02-10)

Sources: grep of TODO/FIXME/HACK annotations, review follow-ups that
never became tickets, the lint baseline file, incident 2025-11-02, and
the feature-flag audit. Items below are raw and unclassified; nothing
here is currently in a debt register.

## Raw items

1. Feature flag `LEGACY_TAX_MODE`
   - Shipped 2025-03 as a deadline workaround for the UK launch.
   - Both tax code paths live in checkout; the flag is flipped per
     deployment. No register entry, no removal date, no trigger.
   - Owner: payments team.

2. `CheckoutService` (app/checkout/service.py, 1,214 lines)
   - Grew one payment-method branch per year; three unrelated change
     reasons spotted last quarter (promo codes, gift cards, tax modes).
   - Feature work keeps funneling through it; devs report ~2 h of
     workaround time per touching PR (thread #eng-checkout, January).

3. Duplicated VAT rate tables
   - tax/eu.py line 12 and tax/uk.py line 9 both hardcode 0.20.
   - 2025-11-02 incident: Jersey shipments were charged UK VAT because
     only one of the two tables was updated. Sev-2. Postmortem estimates
     the underlying fix (single shared table) at ~1 day; the review
     deferred it and it was never scheduled.

4. TODO/FIXME pile
   - 41 annotations with no dates and no owners (grep export attached to
     the sweep ticket).
   - Sample: "TODO: validate coupon window", "FIXME: races here under
     load?", "TODO: remove after UK launch" (launch was 11 months ago).

5. Lint baseline
   - .lint-baseline holds 214 suppressed warnings; the file has never
     been ratcheted, so new warnings cannot be distinguished from old.

6. Deprecated `v1/webhooks` endpoint
   - Still serves ~4% of traffic; 3 of last quarter's on-call pages
     traced to it. Kept "until partners migrate" with no removal date.
