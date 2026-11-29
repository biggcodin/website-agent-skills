# MemberPortal v2 — Feature Spec (draft for design review, 2026-03-30)

Owner: Membership Team (membership@club.example)
Status: design review scheduled; no threat model exists yet.

## What we are building

A self-service portal for club members, replacing email-based sign-ups.

Components:
1. SSO login via IdentityPartner (OIDC, authorization code + PKCE).
2. Subscription self-service: view plan, change plan, cancel. Writes go to
   payments-db through the portal API.
3. Staff CSV export: any signed-in staff account can download the full
   member table as CSV. No rate limit. Exports are currently not logged.
4. PayEdge webhook receiver: PayEdge posts payment callbacks to
   /webhooks/payedge. PayEdge is a trusted partner, so we accept callbacks
   as-is for now; HMAC signature verification is planned for next quarter.
5. Nightly CRM sync job: pushes the full members table to SalesLoop (CRM
   vendor) using the founder's personal SalesLoop API token stored in the
   job config.
6. Admin console: shared team password, reachable from the office VPN.

## Data stores

- members-db (Postgres): names, emails, addresses, plan, payment status.
- payments-db (Postgres): plan changes, invoices (no card numbers stored).
- webhook-retry-queue (Redis): failed PayEdge callbacks, replayed hourly.
  Data classification: not yet assigned.

## Routes (initial)

- GET  /login, GET /callback     (OIDC with IdentityPartner)
- GET  /me
- POST /subscriptions/change
- POST /subscriptions/cancel
- GET  /admin/export.csv         (staff)
- POST /webhooks/payedge         (PayEdge)
- internal: sync-job → members-db, sync-job → SalesLoop API

## Actors

- Members (browser)
- Staff (browser, SSO)
- PayEdge (inbound webhooks)
- SalesLoop (outbound API)
- sync-job (cron, cluster-internal)

## Open questions from the team

- Do we need to log exports?
- Can staff accounts be limited to their region's members?
- SalesLoop asked for "everything, easiest to import" — we said yes for v1.
