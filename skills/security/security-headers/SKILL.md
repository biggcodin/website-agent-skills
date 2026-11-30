---
name: security-headers
description: >-
  Audits and constructs HTTP security response headers: CSP (nonce/hash
  based), HSTS, X-Content-Type-Options, frame options and embedding
  controls, Referrer-Policy, Permissions-Policy, and cookie attributes.
  Includes exact curl inspection commands and header-by-header remediation.
  Use when hardening a web app's responses or investigating header findings.
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: security-headers, csp, hsts, cookies, referrer-policy, permissions-policy
  related: web-vulnerabilities, secure-coding, authn-authz
---

# Security Headers Audit and Construction

## Purpose

Verify that every HTTP response a web app emits carries the correct security
headers, and build correct values (especially a workable Content-Security-
Policy) when they are missing. Output: a header-by-header verdict table,
proposed header configuration, and curl commands the owner can rerun to
confirm.

## Authorization and scope

- Inspect headers only on systems the user owns or has written permission to
  assess. Header inspection is passive (plain GET requests), but consent is
  still required for anything outside the user's own assets.
- Never attempt to bypass or evade existing protections (WAF, header-based
  restrictions); testing evasion is offensive work and out of scope.
- Header changes can break apps (CSP most notably). Always stage first,
  deploy with report-only mode where available, and roll out in steps.
- Refuse requests to craft header configurations intended to defeat
  protections on third-party sites.
- Evidence is captured from response headers only — no exploitation.

## When to use

- Hardening a web app before launch or during a security pass.
- Triage of scanner/header findings ("CSP missing", "no HSTS").
- Building CSP for the first time or migrating from allowlists to
  nonce/hash-based policy.
- Verifying cookie flags across environments.
- Trigger phrases: "security headers", "CSP", "HSTS", "clickjacking",
  "cookie flags", "nosniff".

## When not to use

- Exploiting an XSS that headers would mitigate → `web-vulnerabilities`
  (fix the sink first; headers are defense-in-depth).
- Server/TLS config beyond headers (cipher suites, certs) → out of scope;
  note for infrastructure review.
- API-only services needing minimal headers → still in scope but with the
  API variant of CSP; see decision guidance.

## Prerequisites

- Reachable in-scope environment (staging preferred) for GET requests.
- `curl` available (or an equivalent client that shows raw headers).
- Knowledge of app architecture: which services/CDN emit headers, template
  engine, whether inline scripts exist (drives CSP strategy).
- Cookie inventory: names, purpose, issuer (first vs third party).

## Procedure

1. **Capture baseline headers.** For each key route (home, login, a
   dynamic content page, an API endpoint):
   ```bash
   curl -sD - -o /dev/null https://staging.example.com/
   curl -sD - -o /dev/null -H "Origin: https://example.com" \
        https://staging.example.com/api/items
   ```
   Record which layer emits each header (app, framework, CDN) — duplicate
   values are a common misconfiguration.
2. **Verdict each header** against the reference table:

   | Header | Target value | Notes |
   |--------|--------------|-------|
   | Content-Security-Policy | nonce/hash-based, `default-src 'self'`, no `unsafe-inline` | The primary XSS mitigation layer |
   | Strict-Transport-Security | `max-age=63072000; includeSubDomains; preload` | Only after confirming all subdomains are HTTPS |
   | X-Content-Type-Options | `nosniff` | On every response |
   | Content-Type | Correct MIME on every response | nosniff needs accurate MIME |
   | X-Frame-Options / frame-ancestors | `DENY` or `SAMEORIGIN`; CSP `frame-ancestors` preferred | Prevents clickjacking |
   | Referrer-Policy | `strict-origin-when-cross-origin` (or `no-referrer` for sensitive apps) | Controls URL leakage |
   | Permissions-Policy | Deny unused powerful features (`camera=(), microphone=(), geolocation=()`) | Least privilege for browser APIs |
   | Cross-Origin-Opener-Policy | `same-origin` | Isolates window references |
   | Cross-Origin-Resource-Policy | `same-origin` (or `same-site`) | Blocks cross-origin embedding of resources |
   | Cache-Control | `no-store` on authenticated/sensitive pages | Prevents shared-cache leakage |

3. **Audit cookie attributes.** From `Set-Cookie` lines in the captures:
   `Secure` (HTTPS-only), `HttpOnly` (session cookies), `SameSite=Lax|Strict`
   (CSRF resistance), minimal `Domain`/`Path` scope, explicit expiry. Third-
   party-set cookies need justification.
4. **Build or repair CSP (the hard part).** Recommended path:
   - Start in report-only: `Content-Security-Policy-Report-Only` with a
     report endpoint; collect violations for a release cycle.
   - Move scripts to external files (or emit per-request nonces):
     ```html
     <script src="/app.js" nonce="{{ csp_nonce }}"></script>
     ```
     with header `script-src 'self' 'nonce-<random-per-request>'`.
   - For long-lived inline needs (JSON data islands), hash them:
     `script-src 'sha256-<hash>'`.
   - Set `default-src 'self'`; enumerate only what the app truly uses
     (`img-src`, `style-src`, `connect-src`); avoid `*` and `data:` in
     `script-src`/`object-src`; set `object-src 'none'`, `base-uri 'self'`,
     `frame-ancestors 'none'` (or `self` if embedding is intended).
   - Never include `unsafe-inline` alongside nonces for scripts — it
     defeats the nonce.
5. **Apply changes by layer, not scattered.** Centralize header emission in
   one place (reverse proxy config, framework middleware, or CDN rules) so
   routes can't drift:
   ```nginx
   add_header X-Content-Type-Options "nosniff" always;
   add_header Strict-Transport-Security "max-age=63072000; includeSubDomains" always;
   ```
   (The `always` flag matters — error responses get headers too.)
6. **Verify per environment and per route class.** Re-run the curl capture;
   check HTML pages, API endpoints (a restrictive `default-src 'none'` CSP
   variant is fine for JSON APIs), error pages, and redirects.
7. **Emit the report:** verdict table with evidence (actual header lines),
   proposed configuration diff, and the retest commands.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Legacy app full of inline scripts | Report-only CSP first; migrate inline to nonces file-by-file |
| Third-party scripts unavoidable | Pin their origins; prefer self-hosting; do not relax to `*` |
| JSON API endpoints | Use `default-src 'none'` + `frame-ancestors 'none'` + nosniff; skip doc-oriented headers |
| Subdomain serves plain HTTP | HSTS `includeSubDomains` would break it — fix the subdomain first, then enable |
| CDN strips headers | Fix at CDN config; document the layer that owns each header |
| Header present but duplicated with different values | One owner per header; duplicates are a Medium finding |
| Cookie needed in subdomains | Keep `Domain` narrow (`.app.example.com`), never the registrable root without need |

## Severity reference

| Severity | Example |
|----------|---------|
| High | No CSP alongside known unencoded output sinks; auth cookies without `Secure` |
| Medium | No CSP at all; `SameSite=None` on session cookies; missing HSTS on auth flows |
| Low | Missing nosniff/referrer-policy with no reachable sink; weak Permissions-Policy |
| Info | Header present but could be stricter (max-age low, policy broader than needed) |

Note: headers mitigate but do not fix injection. Rate them with the sink
context in mind — a header gap with a confirmed XSS sink escalates the
overall finding.

## Verification

- Rerun the exact curl commands and confirm each target value appears
  verbatim, once, on every route class tested (including 404/error pages).
- CSP in enforcing mode (not only report-only) after the migration window;
  report endpoint shows zero violations for a release cycle.
- All `Set-Cookie` lines carry the required attributes; none lack `Secure`.
- HSTS max-age ≥ 63072000 (2 years), only when every subdomain supports
  HTTPS; below target, 1 year is acceptable and anything lower is an Info
  finding.
- Report includes proposed-vs-actual diff and rerun commands for the owner.

## Failure handling

- Endpoint unreachable: record which routes were unverified; never test
  out-of-scope hosts to "fill in" the table.
- CSP breaks the app in staging: revert to report-only, fix violations,
  re-enforce; do not ship `unsafe-inline` to avoid breakage.
- Headers set by a platform you can't change (managed host): document the
  limitation, provide the platform's override path if one exists, and rate
  findings with that context.
- Conflicting proxy layers: identify the last hop's behavior with
  trace-style requests and consolidate ownership.

## Limitations

- Headers are response-side only; they cannot compensate for missing
  server-side authz or injection sinks.
- CSP bypass techniques exist for poorly built policies — a strict policy
  reduces but does not eliminate XSS risk.
- Header inspection sees only what the chosen routes return; per-route
  drift outside sampled routes is possible (sample widely).
- Browser-specific behaviors (e.g., header precedence) vary; verify in two
  engines when possible.

## Completion criteria

- [ ] Baseline captures recorded for all route classes.
- [ ] Verdict table complete — every header pass/fix per route.
- [ ] Cookie audit complete with per-cookie verdicts.
- [ ] CSP built or repaired using nonce/hash strategy, staged via
      report-only, then enforced.
- [ ] Header ownership consolidated to one layer.
- [ ] Retest commands delivered and final captures attached to the report.

## References

- [Security standards](../../../standards/security-standards.md) — secure
  defaults and severity scale for rating header findings.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — header
  gaps map mostly to security-misconfiguration categories.
