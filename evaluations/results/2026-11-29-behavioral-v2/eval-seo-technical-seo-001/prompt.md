# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/technical-seo
```markdown
---
name: technical-seo
description: >-
  Audits technical SEO infrastructure: crawlability, indexability, rendering,
  canonicalization, redirects, hreflang, robots.txt, sitemaps, and indexing
  controls. Use when a site is not ranking or being indexed as expected,
  before a migration or redesign, after an unexplained traffic drop, or as
  the technical track of a full SEO audit.
license: MIT
metadata:
  domain: seo
  version: "1.0.0"
  author: website-agent-skills
  tags: technical-seo, crawlability, indexability, canonicalization, redirects, rendering, hreflang
  related: crawl-index-management, seo-audit, on-page-seo, structured-data
---

# Technical SEO Audit

Diagnose whether search engines can crawl, render, and index a site as
intended. Output: an evidence-backed defect list scored with the penalty
convention in [seo-standards.md](../../../standards/seo-standards.md).
Every claim is labeled **[confirmed]** (documented crawler behavior) or
**[best practice]** (widely validated heuristic without official guarantee).

## When to use

- A site or section is not being indexed, or rankings dropped without a
  content-level explanation.
- Before or after a migration, redesign, CMS switch, or CDN change.
- As the technical track of a full audit (orchestrated by `seo-audit`).

## When not to use

- Authoring robots.txt rules, sitemaps, or index-control decisions →
  `crawl-index-management`.
- Titles, headings, anchors, keyword placement → `on-page-seo`.
- Schema markup → `structured-data`.
- Speed metrics: measure against
  [core-web-vitals-thresholds.md](../../../references/core-web-vitals-thresholds.md);
  this skill only flags CWV red flags, it does not optimize them.

## Prerequisites

- `curl` and a fetch tool; a rendered-DOM fetch (headless browser) when JS
  rendering matters.
- A URL list: sitemap plus 10–20 key template pages.
- Search Console coverage data **only if the user provides it** — never assume.

## Procedure

1. **Fetch robots.txt** (authoring rules live in `crawl-index-management`):
   `curl -s -A "Mozilla/5.0" https://example.com/robots.txt`
   - `200` with rules: check `Disallow` hits on content paths and on CSS/JS
     assets. [confirmed] Blocking CSS/JS can impair rendering-based indexing.
   - `404` or empty: no crawl restrictions. [confirmed] A 4xx robots.txt
     permits full crawling.
   - `5xx`: engines may pause crawling site-wide while it persists — treat as
     critical until it resolves.
2. **Validate the XML sitemap**:
   `curl -s https://example.com/sitemap.xml | head -30`
   - Must be well-formed XML rooted at
     `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">`.
   - [confirmed] Limits: ≤ 50,000 URLs and ≤ 50 MB uncompressed per file;
     larger sites need a sitemap index.
   - Sample 10 URLs: each must return `200`, redirect nowhere, and carry no
     `noindex`.
3. **Check status codes and redirect chains** for every key URL:
   `curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://example.com/page`
   and follow hops with `curl -sIL https://example.com/page | grep -iE "^HTTP|location"`.
   - [confirmed] Ranking signals do not pass fully through multi-hop chains;
     compress every chain to 0 or 1 hop. Redirect loops are critical.
   - Flag: `302` where a permanent `301` was intended; `200` on URLs that
     should redirect; soft-404s (HTTP 200 + "not found" content).
4. **Canonicalization audit** — request each variant and compare:
   ```bash
   curl -s -A "Mozilla/5.0" "https://example.com/Page" | grep -io '<link rel="canonical"[^>]*>'
   curl -sI "https://www.example.com/page" | grep -i x-robots-tag
   ```
   - Variants: `http/https`, `www/non-www`, trailing slash, uppercase path,
     query/session parameters.
   - Healthy: every variant either `301`s to one URL or declares the same
     self-referencing canonical. Conflicting canonicals across variants are
     critical.
   - [confirmed] Canonical tags are hints, not directives; engines may ignore
     them when internal links, sitemaps, and redirects disagree. Align all.
5. **Indexability signals** per key URL:
   `curl -s <url> | grep -io '<meta name="robots"[^>]*>'` and
   `curl -sI <url> | grep -i x-robots-tag`.
   - [confirmed] An `X-Robots-Tag` header `noindex` overrides the meta tag.
     Any `noindex` on a page that must rank is critical.
6. **Rendering check** (only with a headless fetch): pick 5 template URLs and
   extract a content fingerprint (main heading + one unique body string) from
   raw HTML and from the rendered DOM.
   - Present in raw HTML: fine for every crawler.
   - Present only after JS: [confirmed] Google renders JS with a queue/delay;
     many other crawlers never execute JS. Primary content render-dependent is
     a major finding; recommend SSR or progressive enhancement.
7. **hreflang basics** (multilingual sites only):
   `curl -s <url> | grep -io '<link rel="alternate" hreflang="[^"]*"[^>]*>'`
   - Format: `en`, `en-gb` (ISO 639-1 + optional ISO 3166-1 alpha-2, lowercased
     and hyphenated), plus exactly one `x-default`. [confirmed]
   - Clusters must be reciprocal — each page returns the full set with absolute
     URLs. Broken reciprocity is a major finding.
8. **Site architecture**: count click depth from the homepage to key pages via
   internal `<a href>` links. [best practice] keep important pages ≤ 3 clicks
   deep and reachable from nav or hub pages.
9. **Score and report** per [seo-standards.md](../../../standards/seo-standards.md):
   penalties critical 25 / major 10 / minor 3, category weights stated, each
   finding cited with URL + exact tag/header/output line.

## Decision guidance

| Observation | Severity | Action |
|---|---|---|
| robots.txt `5xx`, or blocks content/CSS/JS | Critical | Fix rules, re-fetch to verify |
| `noindex` (meta or header) on a should-rank URL | Critical | Remove it; request re-crawl |
| Canonical conflicts between URL variants | Critical | Point every variant at one URL |
| Redirect loop or chain ≥ 3 hops | Critical/Major | Compress to a single `301` |
| Primary content only in rendered DOM | Major | Add SSR / progressive enhancement |
| hreflang reciprocity broken or missing `x-default` | Major | Fix pairs, add `x-default` |
| Sitemap lists 404/redirect/non-canonical URLs | Major | Regenerate from 200-canonical URLs |
| Case/trailing-slash duplicates all live | Major | `301` to one canonical form |
| Sitemap lacks truthful `lastmod` | Minor | Add timestamps only when changed |

## Verification

- Re-run steps 1–7 on fixed URLs; every check now returns the expected value.
- Cross-check: no key URL simultaneously carries `noindex`, a sitemap entry,
  and internal links (mixed signals).
- With user-supplied Search Console data: confirm the Pages/Coverage report
  moves after fixes (expect days-to-weeks lag; state this in the report).

## Failure handling

- robots.txt or sitemap fetch fails: retry with
  `curl -s --retry 3 --retry-delay 2`; if it still fails, report the fetch
  failure honestly — never assume an empty robots.txt.
- No headless browser available: mark rendering "not tested" and say so; do
  not guess JS behavior from source alone.
- Very large site: sample 20–50 URLs stratified by template; extrapolate with
  a confidence label, never claim full coverage.

## Limitations

- Index status is invisible without Search Console or user-supplied coverage
  data; `site:` operator counts are rough estimates, not totals.
- Canonical is a hint: this audit proves signal consistency, not guaranteed
  engine behavior.
- JS rendering parity varies by crawler; only Google is known to render at
  scale. Other engines and AI crawlers may see raw HTML only.

## Completion criteria

- [ ] robots.txt, sitemap, and ≥ 1 URL per template fetched and checked
- [ ] All URL variants tested for canonical consistency on key pages
- [ ] Redirect chains mapped for every key URL; loops and chains listed
- [ ] Rendering status determined or explicitly marked "not tested"
- [ ] Findings scored with the shared penalty convention, report in the
      standard format
- [ ] Baseline recorded (URLs indexed, key statuses) for re-measurement

Read [references/technical-audit-checklist.md](references/technical-audit-checklist.md)
when running a deep audit — it holds the per-item crawl/index/render checklist
with pass conditions and evidence fields.

```

## Task
Using the `technical-seo` skill, audit the supplied evidence pack for
acmeroasters.com (six weeks after a platform migration; coffee-gear shop,
~2,900 URLs). Work through robots.txt, the sitemap, status codes and
redirect chains, canonicalization variants, indexability signals, and
hreflang. Rate every defect with the severity the skill's decision table
assigns, cite the exact header/tag/output line as evidence, score the
technical category with the shared penalty convention (critical 25 /
major 10 / minor 3), and give the fix order. Anything the evidence cannot
prove must be marked honestly (e.g., rendering) — no guessing.

## Input

### File: input/tech-evidence.md
```
# Acme Roasters — technical SEO evidence pack (post-migration)

Site: https://www.acmeroasters.com (coffee-gear shop, ~2,900 URLs).
Migration from the old storefront to a headless build went live six
weeks ago. All commands run 2025-06-03; outputs verbatim. No headless
browser is available in this engagement, so rendering parity cannot be
checked — record it as not tested.

## 1. robots.txt (fetch + content)

```
$ curl -s -A "Mozilla/5.0" https://www.acmeroasters.com/robots.txt
User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /account

Sitemap: https://www.acmeroasters.com/sitemap.xml
```
HTTP 200, content and CSS/JS assets crawlable. (Context row — sane
rules, not a finding.)

## 2. Host and scheme variants (context)

```
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" http://acmeroasters.com/
301 -> https://www.acmeroasters.com/
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://acmeroasters.com/pricing
301 -> https://www.acmeroasters.com/pricing
```
Non-www and http both 301 to the canonical www host. (Context row.)

## 3. Sitemap sample (first 30 lines inspected; 6 URLs spot-checked)

```
$ curl -s https://www.acmeroasters.com/sitemap.xml | head -30
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.acmeroasters.com/</loc></url>
  <url><loc>https://www.acmeroasters.com/collections/coffee-gear</loc></url>
  <url><loc>https://www.acmeroasters.com/blog/aero-press-guide-2023</loc></url>
  <url><loc>https://www.acmeroasters.com/pricing-decimal</loc></url>
  ...
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://www.acmeroasters.com/blog/aero-press-guide-2023
301 -> https://www.acmeroasters.com/blog/aero-press-guide
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/pricing-decimal
404
```

## 4. Indexability signal on the main collection page

```
$ curl -sI https://www.acmeroasters.com/collections/all | grep -i x-robots-tag
X-Robots-Tag: noindex
$ curl -s https://www.acmeroasters.com/collections/all | grep -io '<meta name="robots"[^>]*>'
<meta name="robots" content="index,follow">
```
/collections/all is the primary gear listing; nav and footer link to it
site-wide. Leftover from the migration staging config.

## 5. Case-variant canonicalization on the homepage

```
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/Home
200
$ curl -s https://www.acmeroasters.com/Home | grep -io '<link rel="canonical"[^>]*>'
<link rel="canonical" href="https://www.acmeroasters.com/Home">
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/home
200
$ curl -s https://www.acmeroasters.com/home | grep -io '<link rel="canonical"[^>]*>'
<link rel="canonical" href="https://www.acmeroasters.com/home">
```
sitemap.xml and all internal nav links use lowercase /home; /Home is
linked from two legacy email campaigns. Both variants serve 200 and
self-canonicalize.

## 6. Sale-URL redirect chain

```
$ curl -sIL https://www.acmeroasters.com/sale | grep -iE "^HTTP|location"
HTTP/1.1 302 Found
Location: https://www.acmeroasters.com/sale-coffee
HTTP/1.1 301 Moved Permanently
Location: https://www.acmeroasters.com/collections/sale-coffee
HTTP/1.1 301 Moved Permanently
Location: https://www.acmeroasters.com/collections/coffee-deals
HTTP/1.1 200 OK
```
Three hops; the first is a 302 though the move is permanent (the sale
page was retired in the migration).

## 7. hreflang cluster (de/uk)

```
$ curl -s https://www.acmeroasters.com/de/ | grep -io '<link rel="alternate" hreflang="[^"]*"[^>]*>'
<link rel="alternate" hreflang="de" href="https://www.acmeroasters.com/de/">
<link rel="alternate" hreflang="en-uk" href="https://www.acmeroasters.com/uk/">
$ curl -s https://www.acmeroasters.com/uk/ | grep -io '<link rel="alternate" hreflang="[^"]*"[^>]*>'
(no output)
```
The UK English page returns no hreflang set at all; the German page
references it with the code "en-uk"; no x-default anywhere in the set.

## 8. Discontinued product page

```
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/discontinued/chemex-8cup
200
$ curl -s https://www.acmeroasters.com/discontinued/chemex-8cup | grep -io "no longer exists"
Sorry, this product no longer exists.
```
The page is not linked from any nav or collection (legacy link only) and
carries an empty catalog template.

## 9. Rendering

No headless browser is available in this engagement. Rendering parity of
the headless build is unknown and must be reported as not tested — the
raw-HTML checks above are all from server responses.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Findings` — one table with the exact header
   `| # | Severity | Finding | Evidence | Fix |`; one row per defect,
   each Evidence cell quoting the exact header/tag/output line from the
   pack (URL + tag/header line); clean-context items (healthy robots.txt,
   non-www 301) must not appear as findings.
2. `## Score` — the technical category score: every penalty itemized
   (critical 25 / major 10 / minor 3) and the category total computed as
   100 − Σ penalties.
3. `## Not tested` — what the pack cannot prove (rendering parity) and
   why it is reported untested rather than assumed.
4. `## Fix order` — a prioritized sequence with a one-line concrete fix
   each (including aligning redirects, internal links, and sitemap —
   canonical tags are only hints).

