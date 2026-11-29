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
