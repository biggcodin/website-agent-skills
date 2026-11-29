# Checkout Cloud — Architecture Overview (internal wiki)

Last reviewed: 2026-01-12 by the Platform Team (platform@checkout.example)
This page is the reference diagram reviewers are told to trust.

## Documented topology

- Edge: CDN + WAF terminate TLS; requests pass to api-gateway.
- api-gateway authenticates users (session JWTs) and routes to services.
- Services: storefront, checkout, orders, billing, reporting.
- Data stores: orders-db (Postgres), billing-db (Postgres, card-adjacent
  records), session-store (Redis).
- Async: orders-bus (SQS) connects checkout → orders → billing.

## Documented guarantees (from the January review)

1. No user-facing tier reaches a database directly; every tier talks only
   to its own service API, and each service owns its store.
2. All service-to-service traffic uses mTLS (mesh in strict mode).
3. Databases accept connections only from the service that owns them.
4. The admin plane (kubectl, DB consoles) is reachable only from the ops
   VPN with hardware-key MFA.
5. CI deploys exclusively through the protected pipeline; no human pushes
   to prod clusters directly.

## Ownership and data sensitivity

| Service    | Owner     | Data sensitivity              |
|------------|-----------|-------------------------------|
| storefront | web team  | sessions only                 |
| checkout   | web team  | order totals                  |
| orders     | web team  | order records (customer PII)  |
| billing    | fin team  | card-adjacent billing records |
| reporting  | data team | aggregates only               |

## Registered trade-offs (current)

- T1: Reporting reads nightly orders-db snapshots directly (aggregates
  only, read-only role). Accepted by the platform team, revisit 2026-07.
