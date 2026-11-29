# API Security Deep Checklist

Companion reference for the `api-security` skill. Use as a design-time gate
or an audit checklist. Sections: transport/auth, REST specifics, GraphQL
specifics, gateway/platform, data handling, and lifecycle. Every item is
binary — pass or file a finding.

---

## A. Authentication and tokens

- [ ] Every endpoint requires authentication unless explicitly and
      deliberately public (documented as public in the spec).
- [ ] Auth enforcement is in application/resource code, not only at the
      gateway (a misconfigured route must not become open).
- [ ] Bearer tokens are short-lived; refresh tokens rotate and are
      single-use or bound to a client.
- [ ] Tokens carry minimal claims; scopes checked per endpoint
      (coarse "authenticated" checks are a finding).
- [ ] JWTs: signature algorithm pinned server-side; `alg: none` and key
      confusion rejected; `aud`/`iss` verified; expiry enforced. (Deep dive
      in `authn-authz`.)
- [ ] API keys (if used) are for low-risk server-to-server only, stored
      hashed, revocable, and never used for user identity.
- [ ] Failed auth returns 401 with generic body; no "user exists" style
      differentiators.
- [ ] Credential endpoints (login, token issue, reset) have per-identity
      throttling and anomaly alerts.

## B. REST specifics

- [ ] Object-level authorization on every path parameter and on IDs in
      request bodies (the classic BOLA variant: `PUT /orders/123` with
      `{"id": 456}` must not touch 456).
- [ ] Server derives object ownership from the session/token, never from a
      client-supplied `user_id` field.
- [ ] State-changing verbs only via POST/PUT/PATCH/DELETE; GET endpoints
      never mutate.
- [ ] Idempotency keys accepted on payment/order-like mutations to blunt
      replay.
- [ ] Mass assignment: request binding uses explicit field allowlists
      (DTOs/serializers) — frameworks' auto-binding of unknown fields is a
      finding.
- [ ] Input validation: types, ranges, enum membership, array length caps;
      unknown fields rejected or explicitly ignored by policy.
- [ ] Pagination mandatory on collection endpoints; `limit` capped (e.g.,
      max 100), `offset`/cursor validated; default page size bounded.
- [ ] Filtering/sorting parameters map to an allowlist of columns —
      dynamic ORDER BY from raw strings is a finding (SQL injection vector).
- [ ] Response filtering: each endpoint returns the minimum fields; PII
      fields absent unless the caller's scope requires them.
- [ ] Errors: RFC-style problem bodies with stable codes; no stack traces,
      no SQL fragments, no internal hostnames.
- [ ] File-download endpoints set `Content-Disposition: attachment` and
      validate path parameters against an allowlist (traversal check).
- [ ] Webhook endpoints (inbound) verify signatures (HMAC with shared
      secret, timestamp to blunt replay) before processing.

## C. GraphQL specifics

- [ ] Introspection disabled in production; schema distributed to trusted
      integrators out-of-band.
- [ ] Query depth and complexity limits enforced (reject absurdly nested or
      aliased queries before execution).
- [ ] Resolver-level object authorization: each type/field resolver verifies
      the caller may see the object — "the top-level query checked auth" is
      not sufficient (nested edges leak via relations).
- [ ] Global IDs are opaque (UUID or signed), not sequential integers —
      enumeration resistance.
- [ ] Persisted queries or max-operation-count limits to blunt batching
      abuse (thousands of aliases in one request bypass naive rate limits).
- [ ] Mutations follow the same mass-assignment rules as REST (explicit
      input types).
- [ ] Errors sanitized: no resolver stack traces; error extensions expose
      stable codes only.
- [ ] Subscriptions: auth checked per-connection and per-event; per-client
      message rate caps.
- [ ] GET-based query execution (if enabled) treated as CSRF-relevant —
      require POST + token for mutations.
- [ ] DataLoader/batching does not skip per-object authz when caching
      (cached edge fetches must still check ownership).

## D. Gateway and platform

- [ ] Rate limiting per identity + per IP + per key, with 429 and
      `Retry-After`; stricter buckets on auth and expensive endpoints.
- [ ] Request size caps and timeouts at the edge (body, header count,
      query length).
- [ ] TLS 1.2+ enforced; HSTS set at the edge; no token in query strings
      (they end up in logs).
- [ ] CORS: explicit origin allowlist; no `*` with credentials; preflight
      caching sane.
- [ ] Security headers on API responses (see `security-headers`): at minimum
      a restrictive CSP `default-src 'none'` flavor and
      `X-Content-Type-Options: nosniff`.
- [ ] IP allowlists/zero-trust between internal services; internal APIs not
      reachable from the public gateway.
- [ ] Logging: every authz failure logged with identity, route, and object
      attempted (without logging tokens or PII payloads).
- [ ] WAF/abuse rules cover the known abuse patterns (credential stuffing on
      `/login`, enumeration on `/password-reset`).

## E. Data handling

- [ ] PII fields classified in the schema; responses masked where the
      caller's scope doesn't justify full data (e.g., partial card numbers).
- [ ] Export/report endpoints go through the same object-level authz and
      produce auditable artifacts.
- [ ] Deletion endpoints (GDPR/CCPA paths) actually delete across stores,
      including caches and search indexes, or enqueue a verified deletion
      job.
- [ ] Numeric identifiers for sensitive objects avoided where feasible;
      UUIDs reduce (not eliminate) enumeration.
- [ ] Search endpoints: pagination + authz applied to results, not just the
      query (post-filter authorization is a classic bypass — filter inside
      the query).

## F. Lifecycle and versioning

- [ ] Versioned paths (`/v1`, `/v2`) with documented sunset dates.
- [ ] Old versions run the current authz rules; "legacy bypass" is a
      Critical finding.
- [ ] Deprecation communicated with headers (`Deprecation`, `Sunset`) and
      monitored for lingering callers.
- [ ] New endpoints ship with: authz tests (cross-user), validation tests,
      and rate-limit verification in CI.
- [ ] Spec (OpenAPI/SDL) kept in sync with code — drift is a Low finding
      that misleads integrators into unsafe assumptions.
- [ ] Sandbox/demo environments use synthetic data only — never a copy of
      production PII.

## G. Abuse math quick reference

Use to reason about rate limits without live brute-force testing:

| Scenario | Worst-case math | Suggested control |
|----------|-----------------|-------------------|
| Credential stuffing on `/login` | 10k passwords/user/hour feasible without throttle | Per-identity throttle + step-up (CAPTCHA/lockout at N fails) |
| OTP guessing | 1M codes → ~10% hit at 6 digits without cap | 5 attempts/code lifetime, per-identity throttle |
| Enumeration via `/reset` response codes | 1 req/100ms → full user list in hours | Uniform responses regardless of account existence |
| Unbounded export | `limit=1e6` dumps table in one request | Hard cap + cursor + scope-checked query |
| GraphQL alias batching | 1 request × 1000 aliases ≈ 1000 operations | Max operation/alias count per request |
| Webhook replay | Captured signed body replayed indefinitely | Timestamp + nonce window in signature check |

## H. OAuth2 / OIDC notes for API access

- [ ] Server-to-server flows use client credentials with scoped tokens;
      long-lived static service keys avoided where the IdP supports it.
- [ ] Public clients (SPA/mobile) use authorization code + PKCE; implicit
      flow is a finding.
- [ ] `redirect_uri` validated by exact string match, not prefix.
- [ ] State parameter required and verified on callback (CSRF on the
      auth flow itself).
- [ ] Refresh tokens: rotation enabled, reuse detection revokes the
      family, scoped per client.
- [ ] `id_token` validated (signature, `aud`, `nonce`, `exp`) before
      session issuance; access tokens not used as proof of identity.
- [ ] Token introspection used for opaque tokens at resource servers;
      JWKS cached with rotation tolerance.
- [ ] Scopes map to resource-server checks 1:1 — a scope granted but
      never checked is a finding.

## I. Pre-launch endpoint gate (per new endpoint)

Run this 8-step gate before any new endpoint ships; each step is binary:

1. Declared in the spec with auth requirement (public must be justified).
2. AuthN enforced in resource code, not only gateway config.
3. Object-level authz test exists (cross-principal, automated).
4. Request body binding is an explicit allowlist (no auto-binding).
5. Pagination + caps set on any collection response.
6. Rate-limit tier assigned (stricter for auth/expensive endpoints).
7. Error responses use the stable problem format (no internals leaked).
8. Logged: authz failures and identity on sensitive reads (no secrets
   in log fields).

An endpoint failing any step does not ship; waivers are written,
time-boxed, and owned.

## Finding template (API)

```
### [SEVERITY] API defect — short title
- Endpoint: METHOD /path (version)
- Evidence: test request summary (principal, environment, observed status)
- Abuse scenario: narrative only; no real data touched
- Impact: data/privilege exposed
- Remediation: concrete change (code/config)
- Confidence: confirmed / probable / possible
```
