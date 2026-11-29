# Storefront platform — module map (generated from imports, 2026-01-31)

Generated with static analysis over the current main branch. Direct
import edges only; annotations follow the domain / infrastructure /
interface classification.

## Packages

- `domain/billing` — invoices, price calculation, refund policy
- `domain/catalog` — products, pricing rules
- `app/checkout` — checkout orchestration
- `app/fulfillment` — shipping, inventory reservation
- `infra/payments` — Stripe integration
- `infra/db` — SQLAlchemy session and repositories
- `infra/notifications` — email/SMS adapters, audit hooks
- `web` — HTTP handlers and admin

## Import edges (direct imports, from code)

- `domain/billing/invoice.py` → `stripe_sdk`, `sqlalchemy` (infra/db),
  `infra/payments.refunder`
- `domain/billing/refund_policy.py` → `infra/db.models`
- `domain/catalog` → nothing external (clean)
- `app/checkout` → domain/billing, domain/catalog, infra/db,
  infra/payments, infra/notifications, web.http (6 modules)
- `app/fulfillment` → domain/billing, domain/catalog, infra/db,
  infra/notifications, app/checkout (5 modules)
- `billing/reports.py` ← imported by: app/checkout, app/fulfillment,
  web.admin, web.api, infra/payments, jobs.nightly, jobs.taxexport,
  app/returns, support.tools (9 importers)
- `infra/notifications` → domain/billing, domain/catalog, app/checkout,
  app/fulfillment, web (reaches upward into app and interface layers)

## Notes

- No import linter is configured; the dependency rule (UI/adapters →
  application → domain, domain imports nothing external) is convention
  only and enforced by nobody.
- The `infra/notifications` package currently bundles three clearly
  separate concerns in one package: `templates/` (email content),
  `sms_gateway.py` (provider integration), `audit_hooks.py` (compliance
  event capture).
