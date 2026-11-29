# Churn + incident data (git and incident logs, 2025-08 → 2026-01)

## Churn

- app/checkout/service.py: 96 commits in 6 months (~16/month); touched
  by ~40% of the team's PRs.
- tax/: 14 commits in 6 months; touched by ~30% of the PRs that touch
  checkout flows.
- v1/webhooks handler: 2 commits (kept alive only); no active feature
  work depends on it beyond partner traffic.
- .lint-baseline: 1 commit since creation (added more suppressions).

## Incidents tied to debt items (H2 2025)

- 2025-11-02 Jersey VAT (sev-2, ~6 h including review and the refund
  run) — traced to the duplicated VAT tables.
- 2025-12-19 checkout gift-card failure (sev-3, ~4 h) — traced to a
  workaround branch inside CheckoutService.

## Volume

- Team PR volume: ~40 PRs/month.
- On-call: each v1/webhooks page plus triage averaged ~3 h last quarter.
