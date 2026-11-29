# Quarter change log summary (2025-11 → 2026-01, from git history)

Each row lists the modules a feature had to touch to land.

| Feature                  | Modules touched                                                              |
|--------------------------|------------------------------------------------------------------------------|
| F1 promo codes (Nov)     | app/checkout, domain/billing, domain/catalog, infra/db, web, infra/notifications, jobs.nightly (7 modules) |
| F2 SMS provider swap (Nov)| infra/notifications (sms_gateway.py + templates/) (1 module, contained)     |
| F3 audit log export (Dec)| infra/notifications/audit_hooks.py, jobs, web.admin (3 modules)              |
| F4 tax table update (Dec)| domain/billing, infra/db, jobs.taxexport, web.admin, app/checkout (5 modules) |
| F5 guest checkout (Jan)  | app/checkout, domain/billing, domain/catalog, web, infra/db, app/fulfillment, infra/notifications, infra/payments (8 modules) |

## Observations from the team retro

- infra/notifications was touched by three features for three unrelated
  reasons: the SMS provider swap (F2), the audit export (F3), and guest
  checkout sends (F5).
- F1 and F5 each rippled through 5+ modules; F5 needed coordinated
  releases of checkout, billing, and notifications together.
- No feature in the quarter touched only one module except the SMS
  provider swap, which stayed inside infra/notifications.
- Two review threads proposed "extract a payments port so domain/billing
  stops importing stripe_sdk directly"; both stalled with no written
  decision (no ADR exists).
