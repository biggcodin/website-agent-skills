---
name: authn-authz
description: >-
  Reviews authentication and authorization design: password policy, MFA,
  credential stuffing defense, session management (cookie flags, rotation,
  expiry), RBAC/ABAC/ReBAC models, access-control verification, and JWT
  pitfalls. Use when designing or auditing login flows, sessions, JWTs, or
  permission systems, or answering "who can access what and how do we know".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: authentication, authorization, sessions, jwt, mfa, rbac, cookies
  related: api-security, secure-code-review, security-architecture-review
---

# Authentication and Authorization Review

## Purpose

Evaluate how a system proves identity (authN) and enforces access decisions
(authZ), then deliver prioritized findings and design fixes. Covers password
and credential handling, MFA, session management, access-control models
(RBAC/ABAC/ReBAC), and token standards (JWT) — the two areas where a single
design flaw compromises every downstream control.

## Authorization and scope

- Assess only systems the user owns or has written permission to assess.
- This is a design-and-code review skill: no credential testing against
  live login endpoints, no credential-stuffing trials, no brute force. Any
  behavioral verification uses your own test accounts in a test environment.
- Never handle real user credentials or session cookies from production;
  if incident response requires session revocation, hand exact steps to the
  owner instead of acting on live sessions yourself.
- Refuse requests for bypass techniques, token forgery against systems the
  user doesn't own, or "just try these passwords" workflows.
- Passive-first: read code and config, verify behavior with your own test
  principals only.

## When to use

- Designing or reviewing login, signup, password reset, MFA, or session
  logic.
- Choosing or auditing an authorization model (roles, attributes,
  relationships).
- Assessing JWT/SSO/OAuth integration correctness.
- Post-incident review of account takeover.
- Trigger phrases: "login security", "session management", "JWT validation",
  "RBAC", "MFA design", "who can access what".

## When not to use

- Per-endpoint authz coverage sweeps → `api-security` (BOLA procedure).
- Web vulnerability classes (XSS/CSRF mechanics) → `web-vulnerabilities`.
- Storing credential-like secrets → `secrets-management`.
- Broad architecture review → `security-architecture-review`.

## Prerequisites

- Code/config for: credential storage, login/reset flows, session or token
  issuance, middleware, and permission checks.
- Test accounts (two principals minimum) in a non-production environment.
- The permission model documentation if one exists (roles, policies).
- Framework identity: session library, JWT library, SSO provider.

## Procedure

1. **Map the identity flows.** Diagram: signup → login → session/token →
   logout → password reset → MFA. Note every place identity state is read
   or written. Unlisted flows (magic links, API keys as identity) count too.
2. **Review credential storage.** Passwords hashed with argon2id, bcrypt,
   or scrypt, per-user salt, work factor appropriate for 2024+ hardware.
   Plaintext, MD5/SHA1, unsalted, or fast hashes are Critical. Check that
   email verification tokens and reset tokens are single-use, expiring, and
   stored hashed.
3. **Review password policy and stuffing defense.** Policy should reject
   known-breached passwords and length floor (12+), not arbitrary
   complexity dance. Rate limiting per identity + per IP on login, reset,
   and MFA endpoints; uniform failure responses (no user enumeration);
   breached-password screening; optional bot resistance. Log N-failures
   with alerting.
4. **Review MFA design.** MFA is required for admin roles and offered to
   all users; TOTP/WebAuthn preferred over SMS; backup codes single-use;
   MFA can't be bypassed by re-login ("remember this device" must be
   explicit and bounded); account recovery is the weakest link — review it
   as an alternate authentication path with the same rigor.
5. **Review session management.**
   - Cookies: `Secure`, `HttpOnly`, `SameSite=Lax` (or Strict), scoped
     `Path`/`Domain`.
   - Session IDs: high entropy (128+ bits), regenerated at login and
     privilege change, never in URLs.
   - Expiry: idle and absolute timeouts appropriate to sensitivity; server
     side revocation possible (logout kills server state, not just cookie).
   - Rotation after password change; invalidate all sessions on
     compromise.
6. **Verify authorization model.** Identify the model actually implemented:
   - **RBAC:** roles → permissions mapping exists, least-privilege defaults,
     no "admin" mega-role in app code paths, role changes audited.
   - **ABAC:** attribute policies evaluated server-side with trustworthy
     attributes (not client-sent flags).
   - **ReBAC:** relationship checks at every read path; cached relations
     invalidated on membership change.
   Then verify enforcement points: every route/resolve calls a check;
   deny-by-default; central middleware cannot be skipped via alternate
   routes (old URLs, HTTP methods, trailing slashes).
7. **Test access control behaviorally (test env, own accounts).** With
   principal A's session, attempt B's objects and A-forbidden admin routes;
   expect uniform 403s (404 also acceptable; 200 is a finding). Record
   evidence as endpoint + principal + status only.
8. **Audit JWT usage.** Check: algorithm pinned (reject `none` and
   algorithm confusion HS256/RS256 key swaps); signature actually verified
   on every consumer; `exp`, `aud`, `iss` validated; no sensitive data in
   payload (JWTs are readable); refresh tokens separate from access tokens;
   revocation strategy exists for logout/compromise (short TTL + denylist
   or token introspection).
9. **Rate the findings and propose fixes.** Use the severity table; give
   concrete remediation (library config, middleware snippet, policy change).
10. **Emit the report** with covered/not-covered scope and retest criteria.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Legacy password hashes found | Flag High; plan transparent rehash-on-next-login migration |
| No budget for full MFA | Require it for admin/high-risk roles first; document the gap |
| Framework session defaults | Verify cookie flags and regeneration explicitly; defaults are often wrong |
| Microservices share JWTs | Each service must verify independently; "gateway verified it" is not enough |
| Client-side permission logic (UI hides admin) | Treat as UX only; server checks are the real control |
| ReBAC cache stale-ness suspected | Add invalidation-on-change test to acceptance criteria |
| OAuth public client | Prefer PKCE; never embed client secrets in SPAs/mobile |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | Auth bypass, plaintext passwords, JWT `alg none` accepted, reset for any user |
| High | Missing object authz, no session revocation, SMS-only MFA on admin, unbounded reset tokens |
| Medium | No breached-password check, long session TTLs without idle timeout, introspection leaks |
| Low | Missing `Secure` flag on low-value cookie, verbose login errors |
| Info | Password max-length < 64, missing account-activity notifications |

## Verification

- Every flow in the map (step 1) has an explicit verdict: secure / finding
  with evidence.
- Cookie flags, session regeneration, and timeout behavior verified in
  config or behavior — not assumed from framework docs.
- Behavioral authz tests executed with test principals only; evidence
  recorded as status codes, never with real user data.
- JWT checks include an explicit statement about algorithm pinning and
  revocation strategy.
- Findings format and severity scale match the security standards.

## Failure handling

- Source unavailable (closed SSO product): review the provider's documented
  controls, request their latest audit summary, and mark provider claims
  `probable`.
- Only production exists: config review + own-account login checks only;
  no cross-user probes; defer behavioral authz matrix to staging.
- Permission model undocumented: reconstruct from code (middleware +
  policy files) and confirm the reconstruction with the owner before
  rating findings against it.
- Conflicting frameworks (two session layers): rate as High complexity
  risk and recommend consolidating to one enforcement point.

## Limitations

- Cannot measure real-world password quality; breached-password screening
  effectiveness depends on the data source used.
- Behavioral authz testing only covers sampled endpoints; full coverage
  needs the per-endpoint matrix in `api-security`.
- SSO/IdP internals are trusted within their audit claims.
- Does not cover client-side token storage threats on mobile — flag as
  follow-up.

## Completion criteria

- [ ] Identity flow map complete, all flows verdicted.
- [ ] Credential storage, policy, stuffing defense, and MFA reviewed.
- [ ] Session flags, rotation, expiry, and revocation verified.
- [ ] Authorization model identified and every enforcement point checked.
- [ ] JWT audit complete (algorithm pinning, claims, revocation).
- [ ] Findings severity-rated with concrete fixes; report delivered.

## References

- [Security standards](../../../standards/security-standards.md) — severity
  scale, findings format, secure defaults (deny-by-default, vetted crypto).
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — maps
  authN/authZ defects to the standard categories.
- [Engineering standards](../../../standards/engineering-standards.md) —
  conventions for middleware and policy code changes.
