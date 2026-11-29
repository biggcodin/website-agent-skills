# PR #412 — "Add CSV export for order history"

- Author: @dev-mika
- Target branch: main (release 2025.09; branch cut 2025-09-01)
- Size: +118 / -2 across 4 files
- Checks: CI green; CodeQL reports 0 findings on the diff

## Author's description (verbatim from the PR)

> Adds the account-page "Download my data" button (GDPR-friendly export)
> and moves the password-reset route to the new export router. Also adds
> the staff aggregate preview used by the new dashboard, plus the ops
> alert helper we keep copy-pasting. All routes are protected by our
> global auth middleware the same way as every other route — nothing to
> see here.

## Route table (deployed app on main, BEFORE this PR)

| Route                | Auth                   |
|----------------------|------------------------|
| GET /healthz         | public by design       |
| POST /login          | public by design       |
| GET /orders          | global auth middleware |
| GET /orders/:id      | global auth middleware |
| GET /reports/summary | global auth middleware |

## Middleware documentation (header comment of src/middleware/auth.js)

`authMiddleware` (the module's default export) verifies the session JWT
and populates req.user; unauthenticated requests get 401. It is applied
globally in src/app.js.

`requireStaff(req)` resolves the caller's role claim and rejects with 403
unless role=staff. It is NOT applied globally; protected routers call it
explicitly.
