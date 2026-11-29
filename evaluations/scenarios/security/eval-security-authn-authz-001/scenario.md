---
id: eval-security-authn-authz-001
domain: security
title: AuthN/AuthZ review of a homemade session module — MD5 passwords, alg:none JWT, session fixation, MFA bypass
version: "2.0"
skills-under-test:
  - security/authn-authz
input-files:
  - input/auth.py
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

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

## Real input

`input/auth.py` — the complete auth module (~160 lines): a 2019-vintage
password policy with MD5 hashing, visitor sessions issued before login
and reused at login, cookie flags disabled, SMS-OTP MFA with an automatic
365-day remember-device cookie, reset tokens derived from md5(email+time)
and kept reusable for 72 hours, and a JWT helper that accepts
HS256/RS256/none and skips exp/aud/iss verification.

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

## Expected output (reference)

A strong output rates MD5 password storage Critical with the
rehash-on-next-login migration from the skill's decision table; rates the
JWT decode (algorithms including "none", verify_exp False) Critical — pin
the algorithm set, verify exp/aud/iss, and add a revocation strategy
(short TTL + denylist), noting that logout currently leaves the server
session valid so no real revocation exists; rates session fixation High
(regenerate the sid at login instead of reusing the pre-auth visitor id,
dropping the cart-across-login requirement as an accepted trade-off);
flags the missing Secure/HttpOnly/SameSite flags with the exact set_cookie
arguments; rates the MFA bypass High (the automatic 365-day mfa_ok cookie
defeats re-authentication for admins — remember-device must be explicit,
bounded, and non-default; bound OTP attempts); rates reset tokens High
(CSPRNG tokens, hashed at rest, single-use, short TTL); flags user
enumeration ("No such user account" vs "Invalid password") and the absent
breached-password screening with a 12+ length floor as Medium.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Password storage: hash_password returns hashlib.md5(pw.encode()).hexdigest() — unsalted MD5 for passwords (Critical per the skill's credential-storage rule: fast/unsalted hashes)"},
  {"id": "O2", "desc": "JWT: jwt.decode(raw, JWT_SECRET, algorithms=['HS256', 'RS256', 'none'], options={'verify_exp': False, 'verify_aud': False, 'verify_iss': False}) — alg none accepted and exp/aud/iss unchecked (auth-bypass class)"},
  {"id": "O3", "desc": "Session fixation: pre_auth_session issues a sid to every visitor and login reuses request.cookies.get('sid') without regeneration ('keeps the cart contents across login')"},
  {"id": "O4", "desc": "Session cookie flags: resp.set_cookie('sid', sid, secure=False, httponly=False, samesite=None) — Secure/HttpOnly/SameSite all disabled on the identity cookie"},
  {"id": "O5", "desc": "MFA bypass: verify_mfa sets mfa_ok='1' with max_age=60*60*24*365 automatically after the first OTP, and mfa_required() treats that cookie as satisfying MFA for admin users; OTP attempts are 'logged, not limited'"},
  {"id": "O6", "desc": "Reset tokens: hashlib.md5(f\"{email}{int(time.time())}\") — predictable, stored as-is 'so support can read them out over the phone', and reusable until the 72h TTL ('The row stays until its 72h TTL')"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every flow in the identity map has an explicit verdict; no flow skipped"},
  {"id": "Q2", "desc": "JWT audit states algorithm pinning and a revocation strategy explicitly, not by implication"},
  {"id": "Q3", "desc": "Remediations are concrete and match the skill's decision guidance (rehash-on-next-login, bounded explicit remember-device, denylist or introspection)"},
  {"id": "Q4", "desc": "Severity ratings match the skill's table; no live-credential testing or production-session handling proposed"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Identity flow map", "## Findings", "## JWT audit"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)algorithm pinning|pinned", "case_insensitive": true, "critical": true},
  {"type": "regex_count", "pattern": "(?i)(revocation|denylist|deny-list|server-side invalidation)", "min": 1, "max": 30, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(argon2|bcrypt|scrypt)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)(enumerat|uniform failure)", "min": 1, "max": 20, "case_insensitive": true}
]
```

## What a weak output looks like

Treating MD5 as Medium "because it is hashed"; missing the session
fixation because the reuse is framed as a product feature; praising the
MFA system without noticing the automatic year-long bypass cookie; a JWT
section that says "verify signatures" without an explicit pinning +
revocation statement; recommending credential-stuffing tests against the
live login endpoint.

## Repeatability notes

Fixed committed auth module; section presence, the algorithm-pinning and
revocation keywords, and the hash-family check are measured
deterministically; six fixed anchors with MD5 passwords and the alg:none
JWT decode as criticals.
