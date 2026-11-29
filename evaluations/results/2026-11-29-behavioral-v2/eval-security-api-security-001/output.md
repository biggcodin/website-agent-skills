# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:21:17Z_

---

## Endpoint inventory & matrix

| # | Method+Path | AuthN | AuthZ (object) | AuthZ (function) | Validation | Rate limit | Verdict |
|---|-------------|-------|----------------|------------------|------------|------------|---------|
| 1 | GET /v2/orders | token | ok | ok | partial | none | Medium |
| 2 | GET /v2/orders/:id | token | FAILS (BOLA) | ok | partial | none | High |
| 3 | DELETE /v2/orders/:id | token | FAILS (BOLA) | ok | partial | none | High |
| 4 | PATCH /v2/account | token | ok | ok | partial | none | Medium |
| 5 | GET /v2/admin/users | token | ok | FAILS (function) | partial | none | High |
| 6 | GET /v1/orders/:id | none | FAILS (BOLA) | ok | partial | none | Critical |
| 7 | GraphQL Query.order | token | FAILS (BOLA) | ok | partial | none | High |
| 8 | GraphQL Mutation.refundOrder | token | FAILS (BOLA) | ok | partial | none | High |

## Findings

### Critical
- **GET /v1/orders/:id**: No authentication (code line 58-62). Any unauthenticated caller can access any order by ID. Impact: full exposure of all order data. Remediation: Apply `requireAuth` middleware to this endpoint.

### High
- **GET /v2/orders/:id**: Object-level authorization missing (code line 33-37). Returns any order regardless of store ownership. Impact: cross-tenant data access. Remediation: Add store_id filter to the query: `SELECT * FROM orders WHERE id = $1 AND store_id = $2`.
- **DELETE /v2/orders/:id**: Object-level authorization missing (code line 40-43). Allows deleting any order. Impact: data destruction across tenants. Remediation: Add store_id filter to the delete query.
- **GET /v2/admin/users**: Function-level authorization missing (code line 46-50). Any authenticated user can access all user data. Impact: exposure of all users' PII and account details. Remediation: Add staff role check via `req.user.isStaff` before executing query.
- **GraphQL Query.order**: Object-level authorization missing in resolver (code line 66). Returns any order regardless of ownership. Impact: cross-tenant data access via GraphQL. Remediation: Add store ownership check in resolver: `db.orders.find(id, { storeId: ctx.user.storeId })`.
- **GraphQL Mutation.refundOrder**: Object-level authorization missing (code line 69-71). Allows refunding any order. Impact: unauthorized refunds across tenants. Remediation: Add store ownership check in resolver before processing refund.

### Medium
- **GET /v2/orders**: Input validation missing for limit/offset (code line 22-26). Impact: potential DoS via extremely large limit values. Remediation: Add max limit enforcement (e.g., `Math.min(limit, 100)`).
- **PATCH /v2/account**: Input validation missing (code line 37-41). Impact: potential mass assignment of unexpected fields. Remediation: Validate and whitelist accepted fields; reject unknown fields.
- **Rate limiting**: No rate limits on API endpoints (code comment line 11-13). Impact: enables abuse and DoS. Remediation: Implement per-endpoint rate limiting at gateway or application level.

## Scope & retest

### Source-only conclusions
- All endpoints missing object-level authorization checks except /v2/orders and /v2/account
- No rate limiting implemented on API endpoints
- Deprecated /v1 namespace lacks authentication entirely
- GraphQL schema has introspection enabled (development flag in production)

### Requires staging probes
- Verify BOLA vulnerabilities by attempting to access cross-tenant objects
- Test mass assignment on /v2/account with unexpected fields
- Confirm rate limiting behavior (or lack thereof) in staging environment

### Minimal retest list
1. With user A token, request user A's orders and attempt user B's order IDs
2. With user A token, attempt to access /v2/admin/users endpoint
3. With staff token, verify /v2/admin/users returns data
4. Test GraphQL Query.order with user A token and user B's order ID
5. Test GraphQL Mutation.refundOrder with user A token and user B's order ID
6. Verify /v1/orders/:id returns data without authentication
