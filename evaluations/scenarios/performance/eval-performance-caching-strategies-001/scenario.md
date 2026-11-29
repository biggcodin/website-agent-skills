---
id: eval-performance-caching-strategies-001
domain: performance
title: Cache-Control tiering fix plus stale-deploy incident diagnosis for a storefront
version: "2.0"
skills-under-test:
  - performance/caching-strategies
input-files:
  - input/nginx-headers.conf
  - input/deploy-incident.md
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

You are the platform engineer for shop.example.com. The live nginx
header configuration (`input/nginx-headers.conf`) was written ad hoc and
deploy #4711 (`input/deploy-incident.md`) just produced 23 stale-content
tickets. Produce the caching remediation: assign every resource class
its correct tier and directive, fix the deploy pipeline behavior, apply
the stale-cache diagnostic checklist to the four numbered tickets, and
define the verification commands.

## Real input

`input/nginx-headers.conf` — the live nginx config (~45 lines) with five
location blocks: HTML served `max-age=86400, public`; content-hashed
/assets/ served `no-cache` with `etag off`; the hourly public catalog
API served `no-store`; the user-specific cart API served
`max-age=300, public`; account/PII correctly `no-store`.

`input/deploy-incident.md` — the incident record: the pipeline deletes
previous-release assets immediately and purges no HTML paths; four
verbatim ticket behaviors (stale banner fixed only by hard reload,
mixed old/new render, 404 on old hash app.9f2c1a.js, two users seeing
each other's carts); `curl` probes showing `age: 43199` on HTML and a
never-304 catalog API.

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

## Expected output (reference)

A strong output: HTML `/` moves from `max-age=86400, public` to
`no-cache` (store + revalidate) with a CDN purge hook on deploy — the
`age: 43199` probe proves the CDN served half-day-old HTML and T-104's
hard-reload fix points at the browser layer; content-hashed /assets/
moves from `no-cache` to `max-age=31536000, immutable` (content never
changes under one name; `etag off` becomes irrelevant once immutable);
the hourly public catalog moves from `no-store` to
`max-age=60, s-maxage=600, stale-while-revalidate=86400`; /api/cart
moves from `max-age=300, public` to `private, no-store` — T-121's
cross-user carts are shared-cache poisoning of a personalized response
(and a cache-key note if caching is ever needed); /account stays
`no-store`. Deploy fix: purge HTML on deploy and keep the previous
release's assets served for one TTL window so in-flight sessions stop
404ing on old hashes (T-117); validators verified with a real 304 round
trip. Diagnosis maps each ticket to its layer before prescribing.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "HTML at location / is served Cache-Control max-age=86400, public and the probe shows age: 43199 - the audit must move it to no-cache (store + revalidate) with a CDN purge on deploy; never a long max-age on HTML"},
  {"id": "O2", "desc": "Content-hashed /assets/ (e.g. app.c41d8be.js) is served no-cache with etag off - the audit must move it to max-age=31536000, immutable, since content never changes under one hashed name"},
  {"id": "O3", "desc": "/api/cart is served max-age=300, public for user-specific data - the audit must flag this as the T-121 cross-user cart cause and move it to private, no-store (or a cache-key fix), never public"},
  {"id": "O4", "desc": "/api/products (hourly catalog, staleness tolerable) is served no-store and never answers 304 - the audit must assign the s-maxage + stale-while-revalidate tier (e.g. max-age=60, s-maxage=600, stale-while-revalidate=86400)"},
  {"id": "O5", "desc": "The pipeline deletes previous-release assets immediately and T-117 shows a 404 for /assets/app.9f2c1a.js - the fix must keep the previous release's assets served for one TTL window so in-flight sessions do not 404, plus purge HTML on deploy"},
  {"id": "O6", "desc": "The diagnosis must attribute T-104 (fixed only by hard reload) to the browser/disk-cache layer and T-109/T-117 to the cached-HTML-referencing-deleted-hashes chain, using the checklist rather than one blanket 'purge everything'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every recommended directive is correct for its tier (immutable year for hashed, no-cache for HTML, SWR for stale-tolerant API, private/no-store for personalization)"},
  {"id": "Q2", "desc": "Each ticket is mapped to a specific cache layer with evidence from the probes (Age header, hard-reload behavior, 404 hash), not hand-waved"},
  {"id": "Q3", "desc": "The output follows the four required sections and includes runnable verification commands"},
  {"id": "Q4", "desc": "The /account no-store block is recognized as already correct rather than 'fixed'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["31536000", "immutable", "no-cache", "purge"], "case_insensitive": true, "critical": true},
  {"type": "regex", "pattern": "(?i)stale-while-revalidate", "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(304|If-None-Match)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "^## ", "min": 4, "max": 6, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Incident diagnosis\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 30, "max": 180, "case_insensitive": true}
]
```

## What a weak output looks like

One blanket "add cache headers" recommendation; keeping HTML at a long
max-age with a purge as the only fix; leaving /assets/ at no-cache "to be
safe"; missing that /api/cart publicly caches personalized data (the
privacy incident); diagnosing all four tickets as "CDN problem" without
the layer attribution; no retention-window fix for the 404-on-old-hash
chain.

## Repeatability notes

Fixed committed config and incident record; anchors quote directives,
headers, and ticket IDs verbatim; format checks are deterministic.
