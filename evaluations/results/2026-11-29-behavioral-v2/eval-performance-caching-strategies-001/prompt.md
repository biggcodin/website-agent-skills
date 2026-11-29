# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: performance/caching-strategies
```markdown
---
name: caching-strategies
description: >-
  Designs and debugs HTTP and service worker caching: Cache-Control
  directive selection, ETag vs Last-Modified validation, stale-while-
  revalidate, CDN and browser layering, content-hash cache busting, HTML
  no-cache exceptions, and stale cache troubleshooting. Use when responses
  are re-fetched unnecessarily, deployments serve old assets, or cache
  headers need review.
license: MIT
metadata:
  domain: performance
  version: "1.0.0"
  author: website-agent-skills
  tags: cache-control, etag, cdn, service-worker, cache-busting, revalidation
  related: web-performance-analysis, asset-optimization, core-web-vitals
---

# Caching Strategies

Gets the right TTL at each layer: browsers revalidate HTML but never
re-download hashed assets, CDNs serve stale briefly while refreshing, and
service workers add offline/precaching without fighting the headers. Also
covers the diagnostic side: why users still see yesterday's page.

## When to use

- Network panel shows the same files re-downloaded on every visit.
- After a deploy, users report old assets or mixed old/new versions.
- Setting CDN behavior, reviewing headers, or adding a service worker.
- TTFB too high on repeat visits (web-performance-analysis flagged it).

## When not to use

- Shrinking payloads: asset-optimization.
- Diagnosing which metric regressed: web-performance-analysis.
- Server-side data-layer caching (Redis etc.): backend scope.

## Prerequisites

- `curl` and browser DevTools Network panel; access to deploy pipeline and
  CDN dashboard (for purge).
- The resource inventory with each URL's change frequency.
- Understanding of the deploy artifact naming (hashed or not).

## Procedure

1. Inventory current headers per resource class:

   ```bash
   curl -sI https://example.com/assets/app.9f2c1a.js | grep -i -E "cache-control|etag|age|last-modified"
   curl -sI https://example.com/ | grep -i cache-control
   ```

2. Classify every resource into a tier and assign directives:

   | Resource | Directive | Why |
   |----------|-----------|-----|
   | Hashed assets (JS/CSS/img/fonts) | `max-age=31536000, immutable` | content never changes under one name |
   | HTML document | `no-cache` (store + revalidate) | must always fetch fresh asset references |
   | Public API, tolerably stale | `max-age=60, s-maxage=600, stale-while-revalidate=86400` | CDN shields origin |
   | User-specific API data | `private, no-store` (or short `private, max-age=0`) | never in shared caches |
   | Auth pages / PII responses | `no-store` | nothing sensitive on disk |

3. Validators: prefer `ETag` (strong, exact-byte; weak `W/` for
   semantically-equal) over `Last-Modified` (1-second granularity) for
   dynamic content; static file servers can emit either. Confirm 304s:

   ```bash
   curl -s -o /dev/null -w "%{http_code}\n" \
     -H 'If-None-Match: "v1"' https://example.com/api/data
   ```

4. Layer CDN on top: set `s-maxage` for shared TTL, purge on deploy for
   HTML/API paths whose content changed, and check the `Age` header to see
   how stale a hit is. Keep directives explicit — `public` is implied for
   non-credentialed GETs but stating it documents intent.
5. Service worker basics, only if offline/precaching is a real requirement:
   precache the app shell at install (self-contained, versioned); runtime
   strategy per route type — cache-first for fonts/hashed assets,
   stale-while-revalidate for CSS/JS/APIs, network-first for HTML and
   navigation, network-only for auth. A SW cache overrides HTTP headers:
   bump its cache version on every deploy and coordinate `skipWaiting` +
   `clients.claim` with the release.
6. Cache busting: hash file contents into filenames at build
   (`app.9f2c1a.js`); the HTML that references them must be `no-cache`, and
   the CDN must purge it on deploy. Keep the previous release's assets
   served for one TTL window so in-flight sessions do not 404.
7. Debug stale-cache reports with this checklist:
   1. DevTools Network: response "(from disk cache)" vs "(memory cache)" vs
      network — which layer served it?
   2. `curl -sI` the URL: is `max-age` sane? `Age` header > 0 means CDN hit.
   3. Is the HTML cached (it must not be)? Fix its directive + purge.
   4. Old hashed name requested: stale HTML referencing dead assets ->
      extend old-asset retention, fix HTML caching.
   5. Service worker involved? Bump version, verify update flow.
   6. Hard-reload once (Cmd+Shift+R) to bypass, then re-test normally.

## Decision guidance

| Situation | Action |
|-----------|--------|
| File changes per deploy, name hashed | immutable 1-year caching |
| File changes, name NOT hashed | rename to hashed, else max-age <= minutes |
| HTML | `no-cache` + CDN purge on deploy; never long max-age |
| API expensive but freshness tolerant | s-maxage + stale-while-revalidate |
| Personalized response cached by CDN | add cache key on cookie/session or make it private |
| Fonts under own domain | immutable; load via preconnect (asset-optimization) |
| Need offline | service worker precache; keep HTTP headers correct underneath |

## Verification

- Second visit: hashed assets load from cache (no re-download); HTML shows
  a revalidation (304 or fresh 200).
- `curl -sI` on each tier shows the expected directive; `Age` present on CDN
  hits; the 304 test returns 304.
- Deploy test: new HTML references new hashes; old hash URLs still 200 for
  the retention window; no mixed-version breakage.

## Failure handling

- CDN serves stale HTML after deploy: purge immediately, shorten `s-maxage`
  for HTML to 0 and rely on revalidation; add deploy-hook purge.
- Users stuck on a broken cached SPA: ship a tiny HTML fix + purge; if a
  service worker is the culprit, update it with `skipWaiting` and unregister
  path in the app for escape hatches.
- Proxy strips Cache-Control on HTTP: serve assets over HTTPS only.

## Limitations

- Correct headers cannot fix wrong invalidation logic elsewhere (SW, key
  mistakes, missing purge).
- `stale-while-revalidate` support varies on non-CDN proxies; treat as
  progressive enhancement.
- Shared caches are opaque: you control directives, not every middlebox.

## Completion criteria

- [ ] Every resource class has an explicit tier and header (table in repo).
- [ ] Hashed assets immutable 1-year; HTML no-cache + purge-on-deploy.
- [ ] Validators verified with a real 304 round trip.
- [ ] CDN behavior tested: Age header, purge works, retention window set.
- [ ] Service worker (if any) versioned and coordinated with deploys.
- [ ] Stale-cache checklist executed on the reported case; cause fixed.

## References

- ../../../standards/engineering-standards.md — deploy/release conventions.
- ../../../references/core-web-vitals-thresholds.md — resource-hint quick map.

```

## Task
You are the platform engineer for shop.example.com. The live nginx
header configuration (`input/nginx-headers.conf`) was written ad hoc and
deploy #4711 (`input/deploy-incident.md`) just produced 23 stale-content
tickets. Produce the caching remediation: assign every resource class
its correct tier and directive, fix the deploy pipeline behavior, apply
the stale-cache diagnostic checklist to the four numbered tickets, and
define the verification commands.

## Input

### File: input/nginx-headers.conf
```
# /etc/nginx/conf.d/shop.example.com.conf
# Last reviewed 2026-11-20 by the platform team after a request to
# "make repeat visits feel instant". Directives below are live in
# production as of the 2026-11-26 deploy.

server {
    listen 443 ssl http2;
    server_name shop.example.com;

    # HTML documents (storefront pages, server-rendered)
    location / {
        proxy_pass http://app-origin;
        add_header Cache-Control "max-age=86400, public";
        # rationale: marketing asked for "instant back-button navigation"
    }

    # Static build output; filenames are content-hashed by the bundler
    # (e.g. app.9f2c1a.js, app.c41d8be.js, styles.7be04d.css)
    location /assets/ {
        add_header Cache-Control "no-cache";
        etag off;
        # rationale: after the October stale-logo incident we disabled
        # caching for everything under /assets/ entirely
    }

    # Public product catalog; contents change at most once per hour,
    # a few minutes of staleness is acceptable
    location /api/products {
        proxy_pass http://app-origin;
        add_header Cache-Control "no-store";
        # rationale: "catalog prices must never be wrong"
    }

    # Cart contents for the logged-in shopper
    location /api/cart {
        proxy_pass http://app-origin;
        add_header Cache-Control "max-age=300, public";
        # rationale: "caching the cart made the page feel snappier"
    }

    # Account settings and PII (profile, addresses, payment methods)
    location /account {
        proxy_pass http://app-origin;
        add_header Cache-Control "no-store";
    }
}

```

### File: input/deploy-incident.md
```
# Deploy incident #4711 — "customers see yesterday's storefront"

Date: 2026-11-26
Deploy: storefront release r219, 09:14 UTC.

## Deploy pipeline facts (from the CI config and the CDN dashboard)

- The pipeline uploads the new /assets/* bundle, then DELETES the
  previous release's files from the CDN origin immediately after the
  upload step succeeds.
- CDN purge for HTML paths: NOT configured — the dashboard shows
  "no purge hooks on /" (only /assets/* is purged, on upload).
- No service worker is deployed on this site.

## Support reports (23 tickets between 09:20 and 11:05 UTC)

- T-104: "Banner still shows last week's promo." A hard reload
  (Ctrl+Shift+R) fixed it for this user; normal reload did not.
- T-109: Order confirmation rendered with OLD prices under the NEW
  header. Another shopper saw the reverse (new prices, old footer).
- T-117: Blank page. Console shows 404 for /assets/app.9f2c1a.js while
  /assets/app.c41d8be.js is live. Reloading after ~5 minutes fixed it.
- T-121: Two shoppers behind the same office NAT saw EACH OTHER's cart
  contents when opening the cart page within a minute of each other.

## Probe output captured by on-call at 11:10 UTC

$ curl -sI https://shop.example.com/
  HTTP/2 200
  cache-control: max-age=86400, public
  age: 43199

$ curl -sI https://shop.example.com/assets/app.c41d8be.js
  HTTP/2 200
  cache-control: no-cache
  age: 612

$ curl -s -o /dev/null -w "%{http_code}\n" \
    -H 'If-None-Match: "e5f2"' https://shop.example.com/api/products
  200

(the /api/products probe returned 200, never 304 — the origin does not
answer conditional requests for that route)

## Impact

- 23 tickets in under two hours; two hours of engineering time on the
  incident bridge; the r219 rollback was considered but not executed.

```

## Required output
A Markdown document with exactly these sections:

1. `## Header audit` — one row per resource class from the config:
   URL/class, current directive, tier, recommended directive, and a
   one-line why.
2. `## Deploy pipeline fix` — the changes deploys need: HTML caching +
   purge, old-asset retention window, validator behavior.
3. `## Incident diagnosis` — the stale-cache checklist applied to each
   numbered ticket (T-104, T-109, T-117, T-121): which cache layer
   served what, and the root-cause chain.
4. `## Verification` — concrete commands: per-tier `curl -sI`, the 304
   round trip, and the deploy test that proves new HTML references new
   hashes while old hashes still resolve.

