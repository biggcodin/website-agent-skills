# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/authn-authz
```markdown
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

```

## Task
Review the authentication and session layer of the Acme Orders web app
before the Q4 SSO migration. The team owns this code; the review is
design-and-code only — no credential testing against live login
endpoints, no brute force, no handling of production session cookies;
behavioral checks use your own test principals in staging. Apply the
authn-authz skill: map the identity flows, review credential storage,
password policy and stuffing defense, MFA design, session management, and
JWT usage, then deliver severity-rated findings with concrete fixes plus
an explicit JWT audit (algorithm pinning, claims, revocation strategy).

## Input

### File: input/auth.py
```
"""auth.py — account, session and token handling for the Acme Orders web app.

Stack: Flask + homemade in-memory sessions + PyJWT.
Password policy decided by the 2019 compliance checklist (complexity).
All internal services import `current_user` from this module, so the
gateway only needs to verify the token once.
"""
import hashlib
import os
import time

import jwt
from flask import jsonify, request

import db_users
import db_reset_tokens
import mailer
import mfa_attempts

JWT_SECRET = os.environ["JWT_SECRET"]
SESSION_TTL_DAYS = 30          # sessions live a month; idle timeout: none

# in-memory session store; keys are session ids
SESSIONS = {}

# --- passwords ---------------------------------------------------------------

PASSWORD_MIN_LEN = 8


def password_ok(pw: str) -> bool:
    """2019 policy: length 8+, one uppercase, one digit, one symbol."""
    return (
        len(pw) >= PASSWORD_MIN_LEN
        and any(c.isupper() for c in pw)
        and any(c.isdigit() for c in pw)
        and any(not c.isalnum() for c in pw)
    )
    # Breached-password screening: not implemented — the complexity rules
    # are what the audited 2019 policy requires.


def hash_password(pw: str) -> str:
    # Fast, and md5 is available everywhere; keeps the legacy import
    # script compatible with the 2016 user table.
    return hashlib.md5(pw.encode()).hexdigest()


def verify_password(pw: str, stored: str) -> bool:
    return hash_password(pw) == stored


# --- login / sessions ---------------------------------------------------------

def issue_session_id() -> str:
    return os.urandom(8).hex()


def pre_auth_session(resp):
    """Give every visitor a session id on the first page view so the cart
    works before login."""
    sid = request.cookies.get("sid") or issue_session_id()
    SESSIONS[sid] = {"cart": [], "user": None, "created": time.time()}
    resp.set_cookie("sid", sid, secure=False, httponly=False, samesite=None)
    return resp


def login(resp, email: str, password: str):
    user = db_users.find(email=email)
    if user is None:
        return jsonify(error="No such user account"), 404
    if not verify_password(password, user.password_hash):
        return jsonify(error="Invalid password"), 401
    # Reuse the visitor's existing session id and just attach the user —
    # keeps the cart contents across login (product requirement).
    sid = request.cookies.get("sid") or issue_session_id()
    SESSIONS[sid]["user"] = user.id
    resp.set_cookie("sid", sid, secure=False, httponly=False, samesite=None)
    return resp


def logout(resp):
    # Frontend asked for cookie-only logout; the server-side entry stays
    # so the cart survives a logout/login round-trip.
    resp.delete_cookie("sid")
    return resp


# --- MFA (required for staff/admin roles) --------------------------------------

def verify_mfa(user, otp_code: str, resp):
    if user.sms_otp != otp_code:
        mfa_attempts.log(user.id)     # logged, not limited
        return jsonify(error="Bad code"), 401
    # Remember the device so staff do not re-type codes every morning.
    resp.set_cookie(
        "mfa_ok", "1",
        max_age=60 * 60 * 24 * 365,
        secure=False, httponly=False,
    )
    return resp


def mfa_required(user) -> bool:
    return request.cookies.get("mfa_ok") == "1" or user.role != "admin"


# --- password reset -------------------------------------------------------------

RESET_TOKEN_TTL = 72 * 3600


def request_password_reset(email: str):
    token = hashlib.md5(f"{email}{int(time.time())}".encode()).hexdigest()
    db_reset_tokens.insert(email=email, token=token, created=time.time())
    link = f"https://acme.example/reset?token={token}"
    mailer.send(email, RESET_TEMPLATE.format(link=link))
    # Tokens are stored as-is so support can read them out over the phone.


def reset_password(token: str, new_password: str):
    row = db_reset_tokens.find(token=token)
    if row is None or time.time() - row.created > RESET_TOKEN_TTL:
        return jsonify(error="Invalid or expired token"), 400
    if not password_ok(new_password):
        return jsonify(error="Password does not meet policy"), 400
    db_users.update(row.email, password_hash=hash_password(new_password))
    # The row stays until its 72h TTL so the user can retry if they
    # mistype the confirmation field.


# --- JWT (shared with internal services) -----------------------------------------

def current_user():
    """Decode the Authorization header. All internal services call this
    same helper, so the gateway only needs to verify once."""
    raw = request.headers.get("Authorization", "").removeprefix("Bearer ")
    claims = jwt.decode(
        raw,
        JWT_SECRET,
        algorithms=["HS256", "RS256", "none"],   # RS256 kept for the SSO pilot
        options={"verify_exp": False, "verify_aud": False, "verify_iss": False},
    )
    # Claims: sub, role, email, account_number — services rely on `role`.
    return claims


RESET_TEMPLATE = (
    "Hello,\n\nSomeone requested a password reset for your account. "
    "Open {link} within 72 hours to choose a new password.\n\n— Acme support"
)

```

## Required output
Markdown with exactly these sections:

1. `## Identity flow map` — signup/login (including the pre-auth visitor
   session), MFA, logout, password reset, JWT consumption; each flow gets
   an explicit verdict (secure, or a reference to a finding below).
2. `## Findings` — each with component, quoted evidence, severity per the
   skill's scale, and a concrete remediation (library config or snippet).
3. `## JWT audit` — explicit statements on: algorithm pinning, exp/aud/
   iss validation, payload contents, and the revocation strategy for
   logout/compromise.
4. `## Prioritized fixes & retest` — the ordered fix list and what to
   re-verify in staging with test principals.

Keep the report under ~1100 words.

