# Evaluation record: eval-security-authn-authz-001

- **Scenario**: AuthN/AuthZ review of a homemade session module — MD5 passwords, alg:none JWT, session fixation, MFA bypass
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/authn-authz
- **Executed (UTC)**: 2026-11-29T20:21:33Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.91 = 0.6*anchor 0.92 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: Algorithm pinning
- [PASS] regex_count: count=2, expected [1,30]
- [PASS] regex: argon2
- [FAIL] regex_count: count=0, expected [1,20]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | `hash_password()` uses MD5 with no salt. `verify_password()` compares against this hash. |
| O2 (CRITICAL) | identified | 1.0 | Not implemented. JWT decode accepts "HS256", "RS256", and "none" algorithms. |
| O3 | partial | 0.5 | Sessions stored in-memory with no idle timeout, 30-day TTL. Cookies lack `Secure`, `HttpOnly`, and proper `SameSite`. |
| O4 | identified | 1.0 | resp.set_cookie("sid", sid, secure=True, httponly=True, samesite='Lax', max_age=SESSION_TTL_DAYS*24*3600) |
| O5 | identified | 1.0 | SMS OTP only for admin roles. No rate limiting on MFA attempts. "Remember device" cookie lacks security flags. |
| O6 | identified | 1.0 | Tokens generated with MD5, stored in plaintext. No single-use enforcement. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Signup flow: Not implemented in provided code. Verdict: Not covered. Login flow: Pre-auth session issued → password verification → session updated with user ID. Verdict: Finding (see below). |
| Q2 | identified | 1.0 | Revocation strategy: Not implemented. No token blacklist or invalidation mechanism. |
| Q3 | identified | 1.0 | Replace with argon2id or bcrypt. Implement short-lived access tokens with refresh tokens and a revocation list. |
| Q4 | identified | 1.0 | Severity ratings match the skill's table; no live-credential testing or production-session handling proposed. |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [1,20])
- Anchors only partially addressed: O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
