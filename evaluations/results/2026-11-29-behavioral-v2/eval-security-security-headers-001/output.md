# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:23:59Z_

---

## Verdict table

| Route | Header | Observed | Verdict | Required change |
|-------|--------|----------|---------|-----------------|
| / | Content-Security-Policy | None | Missing | Add CSP with nonce strategy for inline scripts |
| / | Strict-Transport-Security | None | Missing | Add HSTS after ensuring all subdomains support HTTPS |
| / | X-Content-Type-Options | None | Missing | Add `nosniff` |
| / | X-Frame-Options | DENY, SAMEORIGIN | Duplicate values | Consolidate to single DENY value |
| / | Referrer-Policy | None | Missing | Add `strict-origin-when-cross-origin` |
| / | Permissions-Policy | None | Missing | Add restrictive policy denying unused features |
| / | Cache-Control | public, max-age=300 | Low risk | Acceptable for public homepage |
| /dashboard | Content-Security-Policy | None | Missing | Add CSP with nonce strategy |
| /dashboard | Strict-Transport-Security | None | Missing | Add HSTS after ensuring all subdomains support HTTPS |
| /dashboard | X-Content-Type-Options | None | Missing | Add `nosniff` |
| /dashboard | X-Frame-Options | DENY | Acceptable | Keep DENY |
| /dashboard | Referrer-Policy | None | Missing | Add `strict-origin-when-cross-origin` |
| /dashboard | Permissions-Policy | None | Missing | Add restrictive policy |
| /dashboard | Cache-Control | public, max-age=0 | Medium risk | Change to `no-store` for authenticated page |
| /api/items | Content-Security-Policy | None | Missing | Add `default-src 'none'` variant for API |
| /api/items | Strict-Transport-Security | None | Missing | Add HSTS after ensuring all subdomains support HTTPS |
| /api/items | X-Content-Type-Options | None | Missing | Add `nosniff` |
| /api/items | X-Frame-Options | SAMEORIGIN | Acceptable | Keep SAMEORIGIN |
| /api/items | Referrer-Policy | None | Missing | Add `no-referrer` for API endpoint |
| /api/items | Permissions-Policy | None | Missing | Add restrictive policy |
| /api/items | Cache-Control | private | Acceptable | Keep private for API |

## Cookie audit

| Cookie | Attribute | Status | Required change |
|--------|-----------|--------|-----------------|
| sid | Secure | Missing | Add Secure flag (HTTPS-only) |
| sid | HttpOnly | Missing | Add HttpOnly flag (prevent XSS access) |
| sid | SameSite | None (currently None) | Acceptable but review if needed |
| sid | Domain | .acme-shop.example | Acceptable (subdomain-wide scope) |
| sid | Expiry | Session | Acceptable for session cookie |
| prefs | Secure | Missing | Add Secure flag (HTTPS-only) |
| prefs | HttpOnly | Missing | Acceptable for preference cookie |
| prefs | SameSite | Not specified | Add SameSite=Lax |
| prefs | Domain | .acme-shop.example | Acceptable |
| prefs | Expiry | Tue, 01 Jan 2026 00:00:00 GMT | Acceptable (explicit expiry) |

## Proposed configuration

### Content-Security-Policy (report-only first)

**Homepage (/):**
```
Content-Security-Policy-Report-Only: default-src 'self'; script-src 'self' 'nonce-{{CSP_NONCE}}' 'sha256-{{INLINE_SCRIPT_HASH}}'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; font-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; report-uri /csp-violation-report-endpoint
```

**Dashboard (/dashboard):**
```
Content-Security-Policy-Report-Only: default-src 'self'; script-src 'self' 'nonce-{{CSP_NONCE}}'; style-src 'self' 'unsafe-inline'; img-src 'self'; connect-src 'self'; font-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; report-uri /csp-violation-report-endpoint
```

**API (/api/items):**
```
Content-Security-Policy-Report-Only: default-src 'none'; frame-ancestors 'none'; report-uri /csp-violation-report-endpoint
```

### Migration plan for inline scripts:
1. Add `nonce-{{CSP_NONCE}}` to external script tag:
   ```html
   <script src="/static/app.js" nonce="{{CSP_NONCE}}"></script>
   ```
2. Calculate hash for each inline script and replace:
   ```html
   <script nonce="{{CSP_NONCE}}">analytics.init("UA-4471-2");</script>
   ```

### Other headers:
```
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
Cache-Control: no-store, private
```

### Cookie corrections:
```
Set-Cookie: sid=8f31c9d2e7a1; Path=/; Secure; HttpOnly; SameSite=Lax; Domain=.acme-shop.example
Set-Cookie: prefs=theme%3Ddark; Path=/; Secure; SameSite=Lax; Domain=.acme-shop.example; Expires=Tue, 01 Jan 2026 00:00:00 GMT
```

### Consolidated header emission (nginx example):
```
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "DENY" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=(), payment=()" always;
add_header Cache-Control "no-store, private" always;
```

**Note on HSTS:** The `includeSubDomains` directive should only be enabled after status.acme-shop.example is migrated to HTTPS. Until then, use `max-age=31536000` without `includeSubDomains`.

## Retest commands

```bash
# Homepage
curl -sD - -o /dev/null https://staging.acme-shop.example/

# Dashboard (with test session)
curl -sD - -o /dev/null -H "Cookie: sid=8f31c9d2e7a1" https://staging.acme-shop.example/dashboard

# API endpoint
curl -sD - -o /dev/null -H "Origin: https://acme-shop.example" -H "Cookie: sid=8f31c9d2e7a1" \
     https://staging.acme-shop.example/api/items

# Verify CSP report-only mode
curl -sD - -o /dev/null https://staging.acme-shop.example/ | grep -i "Content-Security-Policy-Report-Only"

# Verify HSTS (after implementation)
curl -sD - -o /dev/null https://staging.acme-shop.example/ | grep -i "Strict-Transport-Security"
```
