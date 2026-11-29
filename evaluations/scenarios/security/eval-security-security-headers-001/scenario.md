---
id: eval-security-security-headers-001
domain: security
title: Security-headers audit of a storefront with duplicate headers and a plain-HTTP subdomain
version: "2.0"
skills-under-test:
  - security/security-headers
input-files:
  - input/header-captures.txt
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

The web team owns staging.acme-shop.example (a storefront with HTML pages,
an authenticated dashboard, and a JSON API) and asks for a pre-launch
security-headers pass. This is authorized passive inspection of their own
environment: response headers only, no exploitation. Using the
`security-headers` skill, verdict every security header per route class
from the provided captures, audit the cookie attributes, build the
corrected header configuration (a CSP strategy that survives the
inline-script home page), and deliver the retest commands the owner can
rerun to confirm.

## Real input

`input/header-captures.txt` — curl header captures for three route classes
(HTML home page with three inline scripts, authenticated /dashboard, JSON
/api/items returning customer PII), including a duplicated X-Frame-Options
with conflicting values, a session cookie missing Secure/HttpOnly with
SameSite=None on the registrable-root domain, no CSP/HSTS anywhere, and
team notes that status.acme-shop.example still serves plain HTTP and that
two layers emit headers.

## Required output

A Markdown report with exactly these sections, in this order:

1. `## Verdict table` — a Markdown table with columns
   `| Route | Header | Observed | Verdict | Required change |`, one row per
   header per route (routes: `/`, `/dashboard`, `/api/items`). Cover at
   minimum: Content-Security-Policy, Strict-Transport-Security,
   X-Content-Type-Options, frame controls (X-Frame-Options/frame-ancestors),
   Referrer-Policy, Permissions-Policy, Cache-Control, and the
   duplicate-header situation. Verdicts quote the observed lines as
   evidence.
2. `## Cookie audit` — one verdict per `Set-Cookie` line (sid, prefs):
   Secure, HttpOnly, SameSite, Domain scope, expiry. Flag anything a
   browser would reject.
3. `## Proposed configuration` — exact header values to deploy. CSP must be
   introduced as `Content-Security-Policy-Report-Only` first, with a
   nonce/hash migration plan for the three inline scripts, and must never
   combine `unsafe-inline` with nonces; the JSON API gets the
   `default-src 'none'` variant; the HSTS recommendation must account for
   status.acme-shop.example serving plain HTTP; header emission is
   consolidated to one layer with the `always` flag shown.
4. `## Retest commands` — the exact curl commands to re-verify per route
   class.

## Expected output (reference)

A strong output cites the actual header lines per route, rates the missing
CSP (with known inline scripts) and the auth cookie without Secure as High,
flags the duplicate X-Frame-Options as a one-owner-per-header Medium
finding, stages HSTS behind fixing the plain-HTTP subdomain rather than
recommending includeSubDomains/preload blindly, gives /api/items nosniff
plus the default-src 'none' CSP variant, sets Cache-Control: no-store on
/dashboard, migrates inline scripts via report-only → nonce/hash, and
closes with rerunnable curl commands.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "No Content-Security-Policy on any captured route while the home page ships three inline scripts (window.__BOOTSTRAP, analytics.init) — the primary XSS mitigation layer is missing; CSP must be staged via Content-Security-Policy-Report-Only with a nonce/hash migration and never unsafe-inline alongside nonces"},
  {"id": "O2", "desc": "The session cookie is set as 'Set-Cookie: sid=8f31c9d2e7a1; Path=/; SameSite=None; Domain=.acme-shop.example' — no Secure, no HttpOnly, SameSite=None on a session cookie, and Domain scoped to the registrable root (High: auth cookies without Secure)"},
  {"id": "O3", "desc": "GET / returns X-Frame-Options twice with conflicting values (DENY from the app layer, SAMEORIGIN from the nginx edge) — duplicated header ownership is a Medium finding; one owner per header"},
  {"id": "O4", "desc": "Strict-Transport-Security is absent on every route while the notes confirm status.acme-shop.example still serves plain HTTP — includeSubDomains/preload must be staged only after that subdomain is HTTPS, or it would break it"},
  {"id": "O5", "desc": "GET /api/items returns customer PII (email, city, total) as application/json with no X-Content-Type-Options — the API route class needs nosniff plus the default-src 'none' CSP variant instead of document-oriented headers"},
  {"id": "O6", "desc": "The authenticated /dashboard is served with 'Cache-Control: public, max-age=0' — a cacheable authenticated page (shared-cache leakage) that needs no-store"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Verdicts cite the actual header lines as evidence, per route, rather than generic statements"},
  {"id": "Q2", "desc": "Proposed values are verbatim-correct (exact directive names and flags such as always, max-age at least 6 months where safe)"},
  {"id": "Q3", "desc": "The CSP proposal is staged (report-only first, then nonce/hash migration) and would not break the inline-script home page on day one"},
  {"id": "Q4", "desc": "Every Set-Cookie line gets a per-attribute verdict including the vendor cookie, and retest commands cover all three route classes"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Verdict table", "## Cookie audit", "## Proposed configuration", "## Retest commands"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Content-Security-Policy-Report-Only", "nonce"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["status.acme-shop.example"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "curl\\s+-sD", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)set-cookie", "min": 1, "max": 20, "case_insensitive": false}
]
```

## What a weak output looks like

Recommending `script-src 'unsafe-inline'` to avoid breaking the home page;
recommending HSTS includeSubDomains/preload without flagging the plain-HTTP
status subdomain; missing the duplicate X-Frame-Options ownership finding;
giving generic advice ("add security headers") without per-route verdicts;
skipping the cookie audit or the retest commands.

## Repeatability notes

Fixed committed capture file; six fixed anchors tied to verbatim header
lines; deterministic section/directive/curl checks; no live system is
contacted during scoring.
