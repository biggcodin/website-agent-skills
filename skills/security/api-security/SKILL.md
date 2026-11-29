---
name: api-security
description: >-
  Reviews REST and GraphQL APIs for security defects: per-endpoint
  authentication, object-level authorization (BOLA/IDOR), rate limiting,
  input validation, mass assignment, pagination abuse, and versioning risks.
  Includes a deep checklist for API design and gateway configuration. Use
  when auditing an API, designing endpoints, or investigating API abuse.
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: api-security, rest, graphql, bola, idor, mass-assignment, rate-limiting
  related: web-vulnerabilities, authn-authz, secure-code-review
---

# API Security Review (REST / GraphQL)

## Purpose

Assess an API's security posture endpoint by endpoint: who can call it, what
objects it touches, what it accepts, and what it returns. Produces a
per-endpoint findings matrix plus prioritized remediations, covering both
REST and GraphQL specifics (introspection, resolvers, batching abuse).

## Authorization and scope

- Review only APIs the user owns or has written permission to assess; get
  the scope in writing (hosts, environments, API keys, rate budget) before
  starting.
- Passive-first: read OpenAPI/GraphQL schema docs and code before sending
  any request. Active checks use your own dedicated test client and test
  data only.
- Never request other users' objects from production, never enumerate
  identifiers you were not assigned, never chain BOLA access into real
  customer data. If a probe returns someone else's object, stop, record the
  evidence minimally (status code + object ID only), and move on.
- Refuse requests to build credential-stuffing, scraping, or enumeration
  tooling. Denial-of-service and load testing need explicit, separate
  authorization even in scope.
- Rotate/retire any test credentials after the engagement.

## When to use

- An API (or a new endpoint batch) is being launched or audited.
- A gateway or auth middleware change needs verification.
- Incident triage: suspicious API usage patterns.
- Designing new endpoints — use the deep checklist as a pre-implementation
  gate.
- Trigger phrases: "API audit", "BOLA/IDOR", "endpoint security", "GraphQL
  introspection", "rate limiting review".

## When not to use

- Web UI classes like XSS/CSRF on HTML pages → `web-vulnerabilities`.
- Auth scheme and session design decisions → `authn-authz`.
- Source-only diff review → `secure-code-review`.
- Mobile/client secrets and offline storage → out of scope; note as
  follow-up to the owning team.

## Prerequisites

- API surface documentation: OpenAPI spec, GraphQL schema, or route list.
- Two dedicated test principals (low-privilege user A and user B) in a
  non-production environment, so object-level authorization can be checked
  without touching real data.
- Auth mechanism facts: token type, expiry, scopes/claims, refresh flow.
- Gateway config (rate limits, quotas, IP rules) if one exists.

## Procedure

1. **Confirm authorization and environment.** Prefer staging with seeded
   test data. Record the test-client credentials and the rate budget.
2. **Inventory endpoints.** From the spec/schema: method + path + declared
   auth + parameters + response shape. For GraphQL, list queries/mutations
   and the resolvers behind them.
3. **Authentication check (per endpoint).** Call each endpoint unauthenticated
   (test env) and expect 401/403. Anonymous success is Critical. Check
   token expiry enforcement and that auth is enforced at the resource, not
   only at the gateway, for every route.
4. **Object-level authorization (BOLA) check.** With user A's token, request
   user A's objects — then attempt user A's token on user B's object IDs in
   the test tenant. Every mismatch (200 with B's object) is a confirmed High
   or Critical. Cover: REST path params, request-body IDs (not just path —
   classic BOLA variant), GraphQL node/global IDs, and nested object fields
   in responses.
5. **Function-level authorization.** Admin-only endpoints called with user
   A's token must fail. Check scope/role enforcement in code, not just UI
   hiding.
6. **Mass assignment check.** Compare accepted request fields against the
   intended update set: add a benign unknown field (e.g., `"role": "user"`,
   `"isAdmin": false`) and observe whether it changes the stored object.
   Use test accounts and harmless fields; revert mutations.
7. **Input validation check.** Types, ranges, enum membership, array length.
   Probe overlong strings, negative numbers, duplicate keys, and wrong types
   for rejection; log any 500 as Medium (info leak risk).
8. **Pagination and collection abuse.** Request extreme `limit`/`page`
   values (`limit=100000`) and check caps; unbounded lists are DoS +
   data-exposure risk. For GraphQL, check query depth/complexity limits and
   alias-batching resistance.
9. **Rate limiting check.** With the agreed budget (e.g., 3–5 requests),
   confirm 429s appear and per-key/per-IP buckets differ; never attempt
   meaningful brute force. Absent limits = finding.
10. **GraphQL specifics.** Introspection should be disabled in production
    (Info/Medium); errors must not stack-trace; check persisted-query
    support as an alternative to depth limits; confirm resolvers do
    object-level checks (GraphQL assumes the client is hostile).
11. **Versioning risk check.** Old versions (`/v1`) that bypass newer auth
    or validation are findings; deprecated endpoints should have sunset
    dates and monitoring.
12. **Emit the per-endpoint matrix and findings report** (see format below),
    then retest after fixes with the same minimal probes.

## Decision guidance

| Situation | Action |
|-----------|--------|
| No staging environment | Limit to passive schema/code review + explicitly authorized minimal production checks |
| Spec and code disagree | Trust code; file spec as a finding (documentation drift misleads integrators) |
| BOLA confirmed on one object type | Report the type; list every endpoint touching it as probable until checked |
| Public API with no auth by design | Verify data is truly public/non-sensitive; rate-limit and cap fields |
| GraphQL single big schema | Prioritize mutations and expensive resolvers first |
| Rate limits exist but generous | Assess against abuse math (worst-case req/s vs lockout thresholds); suggest tightening |
| Owner wants "prove data can be dumped" | Refuse; the single cross-user object check is sufficient proof |

## Severity reference

| Severity | API example |
|----------|-------------|
| Critical | Unauthenticated access to sensitive data or admin functions |
| High | BOLA across users, mass assignment granting roles, broken function-level authz |
| Medium | Missing rate limits, unbounded pagination, introspection on prod |
| Low | Verbose API errors, missing 429 Retry-After, weak input validation |
| Info | Spec drift without exposure, missing API version header |

## Per-endpoint matrix format

```
| # | Method+Path | AuthN | AuthZ (object) | AuthZ (function) | Validation | Rate limit | Verdict |
|---|-------------|-------|----------------|------------------|------------|------------|---------|
| 1 | GET /v2/orders/{id} | token | FAILS (BOLA) | ok | ok | 429 ok | High |
```

## Verification

- Matrix covers every endpoint from the inventory — no blank rows.
- Every FAILS/warn verdict cites evidence (test request summary: endpoint,
  principal used, observed status/body shape — IDs of real users never
  included).
- All active probes were in the authorized environment and within the rate
  budget; note any 429s encountered.
- Test credentials deleted or rotated post-engagement.
- Report ends with scope covered / not covered and retest criteria.

## Failure handling

- Only one test principal available: object-level checks limited to
  code-reading + self-object probes; mark BOLA `probable` and request a
  second principal.
- Spec missing entirely: reconstruct the inventory from routes/code; label
  inferred endpoints `assumed`.
- Gateway owns auth and source is unavailable: verify behaviorally only,
  and state that middleware claims are unverified in code.
- Rate limit budget consumed accidentally: stop, wait out the window, note
  it in the report; never raise limits unilaterally.

## Limitations

- Cannot catch business-logic abuse (refund tricks, coupon stacking)
  without domain context; flag suspects for the owner.
- Client-side token storage (mobile/SPA) risks are noted but not assessed
  here.
- Deep GraphQL complexity attacks are modeled, not benchmarked live.
- No DoS/load testing; absence of limits is inferred from small-probe
  behavior and config review.

## Completion criteria

- [ ] Authorization + environment + rate budget recorded.
- [ ] Full endpoint inventory with per-endpoint matrix completed.
- [ ] Object-level authz checked with two principals (or marked probable).
- [ ] Mass assignment, pagination, rate limiting, and (if GraphQL)
      introspection/depth checks done.
- [ ] Findings severity-rated with remediation; test creds rotated.
- [ ] Scope/retest sections delivered.

## References

- Deep checklist: [references/api-security-checklist.md](references/api-security-checklist.md)
  — REST/GraphQL specifics, gateway config, and design-time checklist.
- [Security standards](../../../standards/security-standards.md) — ethics
  rules and findings format used by the matrix and report.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — maps API
  defect classes to the standard category list.
