# Evaluation record: eval-security-security-headers-001

- **Scenario**: Security-headers audit of a storefront with duplicate headers and a plain-HTTP subdomain
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/security-headers
- **Executed (UTC)**: 2026-11-29T20:23:59Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex: curl -sD
- [PASS] regex_count: count=2, expected [1,20]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Add CSP with nonce strategy for inline scripts | Add CSP with nonce strategy | Add `default-src 'none'` variant for API |
| O2 (CRITICAL) | identified | 1.0 | Add Secure flag (HTTPS-only) | Add HttpOnly flag (prevent XSS access) | Add SameSite=Lax |
| O3 | identified | 1.0 | Duplicate values | Consolidate to single DENY value |
| O4 | identified | 1.0 | Add HSTS after ensuring all subdomains support HTTPS | The `includeSubDomains` directive should only be enabled after status.acme-shop.example is migrated to HTTPS |
| O5 | identified | 1.0 | Add `nosniff` | Add `default-src 'none'` variant for API |
| O6 | identified | 1.0 | Medium risk | Change to `no-store` for authenticated page |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | Content-Security-Policy | None | Missing | Add CSP with nonce strategy for inline scripts | |
| Q2 | identified | 1.0 | max-age=31536000; includeSubDomains; preload | add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always; |
| Q3 | identified | 1.0 | Content-Security-Policy-Report-Only: default-src 'self'; script-src 'self' 'nonce-{{CSP_NONCE}}' 'sha256-{{INLINE_SCRIPT_HASH}}' |
| Q4 | identified | 1.0 | | sid | Secure | Missing | Add Secure flag (HTTPS-only) | | sid | HttpOnly | Missing | Add HttpOnly flag (prevent XSS access) | |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
