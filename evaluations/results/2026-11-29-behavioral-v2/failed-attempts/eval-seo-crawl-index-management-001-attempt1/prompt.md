# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/crawl-index-management
```markdown
---
name: crawl-index-management
description: >-
  Controls what search engines crawl and index: robots.txt authoring rules,
  XML sitemap generation best practices, crawl budget concepts,
  noindex/nofollow/canonical decision tables, internal link architecture,
  orphan page discovery, and URL parameter handling. Use when setting index
  policy, generating sitemaps, fixing what gets indexed, or managing crawl
  behavior on large or parameterized sites.
license: MIT
metadata:
  domain: seo
  version: "1.0.0"
  author: website-agent-skills
  tags: robots-txt, xml-sitemap, crawl-budget, noindex, canonical, orphan-pages, url-parameters
  related: technical-seo, seo-audit, geo-technical
---

# Crawl and Index Management

Decide and enforce what engines should crawl and index: author robots.txt
and sitemaps correctly, choose the right exclusion mechanism per URL class,
and keep every intended page linked. Complements `technical-seo` (which
audits; this skill authors and decides).

## When to use

- Writing or revising robots.txt, sitemaps, or index-exclusion policy.
- Wrong URLs showing in results (parameters, staging, duplicates).
- Large site (> ~10k fast-changing URLs) with crawl inefficiency symptoms
  (stale pages in results, fresh pages missing).

## When not to use

- Diagnosing why indexing broke → `technical-seo`.
- AI-crawler-specific robots decisions → `geo-technical`.

## Prerequisites

- `curl`; URL inventory (sitemap export or crawl); environment map
  (staging vs production hostnames).

## Procedure

1. **Author robots.txt** — confirmed syntax rules:
   - Directives group per `User-agent:`; blank line ends a group.
   - `Disallow:`/`Allow:` use path prefixes; `*` wildcard and `$` anchor
     supported [confirmed for Google/Bing]. **Longest (most specific) path
     rule wins** [confirmed], overriding group order.
   - `Sitemap:` line (absolute URL) allowed anywhere.
   - `Crawl-delay:` is honored by Bing/Yandex but **ignored by Google**
     [confirmed] — never rely on it for Google rate limiting.
   ```text
   User-agent: *
   Disallow: /cart
   Disallow: /search?
   Disallow: /*?sort=
   Allow: /*?page=
   Sitemap: https://example.com/sitemap.xml
   ```
2. **Generate the sitemap** — best practices:
   - Include only indexable canonical URLs: HTTP 200, no `noindex`, no
     redirect, self-canonical.
   - [confirmed] Limits: ≤ 50,000 URLs and ≤ 50 MB (uncompressed) per file;
     use a sitemap index beyond that. Gzip the file(s).
   - Emit `lastmod` only when content actually changed; absolute URLs only.
   - Announce it via the `Sitemap:` line and Search Console submission.
     [confirmed] Google retired sitemap ping endpoints (2023) — do not use.
3. **Choose the exclusion mechanism** per URL class (the core decision
   table):

   | Goal | Mechanism | Why |
   |---|---|---|
   | Never crawl (admin, cart, search) | robots.txt `Disallow` | Saves crawl budget |
   | Never index, crawling OK | `noindex` meta or `X-Robots-Tag` | Only the crawler can read it |
   | Merge duplicate URLs | `rel=canonical` | Consolidates signals to one URL |
   | Permanently moved | `301` redirect | Passes signals, updates the index |
   | Don't vouch for a link | `rel="nofollow"` on the anchor | Crawl budget unaffected |
   | Forget an old URL | `410 Gone` after removing links | Fastest explicit de-indexing signal |

   **Never combine robots.txt `Disallow` + `noindex` on the same URL**
   [confirmed]: the disallow blocks reading the `noindex`, and the URL can
   linger in results. Pick one mechanism per intent.
4. **Manage crawl budget** [confirmed concern mainly on large sites]:
   - Reduce wasted crawls: `Disallow` parameter/no-value paths (step 1
     pattern), fix `5xx`s, kill infinite spaces (faceted combinations,
     calendar pages).
   - Keep internal links pointing at canonical, 200 URLs only.
   - Publish changed pages in the sitemap with honest `lastmod`.
5. **Audit internal link architecture**:
   - HTML `<a href>` links only for discovery paths [confirmed: crawlers
     follow href anchors; JS-only navigation is unreliable].
   - Hub-and-spoke: categories link to detail pages and back; depth ≤ 3.
6. **Find orphan pages** (in sitemap/indexed but zero internal links):
   ```bash
   grep -rhoE 'href="/[^"]*"' ./crawled-html/ | sort -u > linked.txt
   curl -s https://example.com/sitemap.xml | grep -oE '<loc>[^<]*' | \
     sed 's/<loc>//' | sort -u > sitemap_urls.txt
   comm -23 sitemap_urls.txt linked.txt
   ```
   Every line printed needs internal links — or a documented reason to stay
   unlinked (e.g., paid landing page).
7. **Handle URL parameters**:
   - Sorting/filtering: `Disallow: /*?sort=`, `/*?filter=` style rules.
   - Tracking params (`utm_*`): canonical to the clean URL; optionally
     `Disallow` their crawl (parameters add nothing indexable).
   - Pagination: keep crawlable, self-referencing canonical per page
     [best practice; `rel=prev/next` was retired by Google, confirmed 2019].
8. Verify end-to-end per the shared standard
   [seo-standards.md](../../../standards/seo-standards.md).

## Decision guidance

| Situation | Action |
|---|---|
| Staging subdomain reachable | `Disallow: /` + auth; never rely on obscurity |
| Page must disappear from results fast | Remove links, then `410` (or `noindex` if crawlable) |
| Duplicate content with no clean winner | Canonical to the strongest, keep others crawling |
| Crawl budget wasted on parameters | robots.txt patterns (step 1) |
| robots.txt Disallow + noindex needed "just in case" | Pick exactly one; combined use backfires |
| New section launch | Sitemap + 2–5 internal links from related hubs before launch |

## Verification

- `curl -s https://example.com/robots.txt` reflects the intended rules;
  test 3 sample URLs against the longest-match rule manually.
- Sitemap: every sampled URL returns 200, self-canonical, no `noindex`.
- `comm` step prints no unintended orphans.
- Search Console (if provided): sitemap processed, "Discovered - currently
  not indexed" shrinking over weeks.

## Failure handling

- No crawl export available: rebuild `linked.txt` from the homepage + top
  20 hub pages only; state the sampling in the report.
- Sitemap generated by CMS you can't edit: report exact violations and the
  CMS-level fix; never hand-edit generated files silently.
- Conflicting stakeholder requirements (e.g., "block and noindex"): explain
  the mechanism conflict and propose the single mechanism that matches the
  actual goal.

## Limitations

- robots.txt is advisory: legitimate engines comply [confirmed]; hostile
  bots ignore it — access control is a server concern.
- De-indexing latency is not controllable; `noindex`/`410` work within
  re-crawl cycles.
- Crawl-budget impact can only be inferred from Search Console crawl stats
  (user-provided); no direct measurement here.

## Completion criteria

- [ ] robots.txt authored/validated with longest-match tests
- [ ] Sitemap(s) contain only 200, canonical, indexable URLs; limits respected
- [ ] Every excluded URL class mapped to exactly one mechanism
- [ ] No Disallow+noindex overlaps (grep the policy table to confirm)
- [ ] Orphan list resolved or documented
- [ ] Changes reported per seo-standards.md with a re-check date

```

## Task
Using the `crawl-index-management` skill, audit the deployed robots.txt
and sitemap of Northwind Gear (www.northwindgear.com, ~8,400 URLs) against
the URL-class goals in the evidence file, then author the corrected index
policy. For every URL class choose exactly ONE exclusion/consolidation
mechanism (robots.txt Disallow, noindex/X-Robots-Tag, rel=canonical, 301,
410, or internal-link fix), author the replacement robots.txt, list the
sitemap corrections, and resolve the orphans — documenting why each
mechanism is the right one and calling out any place where two mechanisms
must never be combined.

## Input

### File: input/robots.txt
```
# northwindgear.com robots.txt
# deployed 2025-02-03 by the platform team; last reviewed at launch
User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /account
Disallow: /blog/
Disallow: /search?
Disallow: /*?sort=
Crawl-delay: 5

# Dedicated Googlebot group (added after a crawl spike in January)
User-agent: Googlebot
Disallow: /cart
Disallow: /checkout
Disallow: /account
Disallow: /blog/
Disallow: /search?
Disallow: /*?sort=
Crawl-delay: 5

# Allow ad landing verification
User-agent: Mediapartners-Google
Disallow:

# Aggressive SEO tools observed hammering the site
User-agent: AhrefsBot
Crawl-delay: 10

Sitemap: http://northwindgear.com/sitemap.xml

```

### File: input/sitemap-sample.xml
```
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.northwindgear.com/</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/collections/trail-packs</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/collections/trail-packs?page=2</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/products/summit-45-pack</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/products/ridge-65-pack</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/blog/water-filter-guide</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/blog/layering-101</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/guides/daypack-sizing</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/guides/ten-essentials</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/old-pricing</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/careers-2023</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://staging.northwindgear.com/spring-sale</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>http://northwindgear.com/outdoor-gear</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/internal/holiday-teaser</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/promos/black-friday-2024</loc><lastmod>2025-01-15</lastmod></url>
  <url><loc>https://www.northwindgear.com/promos/members-weekend</loc><lastmod>2025-01-15</lastmod></url>
</urlset>
<!-- sampled 16 of 8,412 URLs for policy review -->

```

### File: input/url-classes.md
```
# Northwind Gear — URL classes, goals, and observed issues

Site facts: canonical host https://www.northwindgear.com, ~8,400 URLs,
templates: home, category, product, blog post, guide, campaign.
Evidence sources: May 2025 server logs, a 500-URL crawl, and manual
header checks. All observations below were verified on 2025-06-02.

## Goals per URL class

| URL class | Goal |
|---|---|
| /cart, /checkout, /account | never crawl |
| /search results pages | never crawl; zero indexable value |
| /blog/* (214 URLs) | must rank |
| /collections/*, /products/*, /guides/*, home | must rank |
| faceted ?filter=color&filter=size URLs | never crawl; no indexable value |
| ?sort= URLs | never crawl |
| ?page=N pagination | crawlable; each page independently indexable |
| /promos/* campaign pages | time-bound; ended campaigns should disappear from results |
| staging host | never crawl, never index, never public |
| utm_* tagged URLs | index only the clean URL |

## Observed issues (with evidence)

1. robots.txt contains `Disallow: /blog/` in both the `*` and `Googlebot`
   groups. The blog is a must-rank class and 214 blog URLs are still
   listed in sitemap.xml — blocked for crawling while announced for
   indexing.
2. /search URLs are doubly excluded: robots.txt has `Disallow: /search?`
   AND the responses send `X-Robots-Tag: noindex` (verified:
   `curl -sI "https://www.northwindgear.com/search?q=pack" | grep -i x-robots`).
   The two mechanisms must not be combined on the same URLs — pick one.
3. `Crawl-delay: 5` is set in both groups and again in a dedicated
   Googlebot group. The platform team added it "to slow Google down"
   after the January crawl spike.
4. Sitemap violations visible in the sample: /old-pricing redirects 301 to
   /pricing; /careers-2023 returns 404; https://staging.northwindgear.com/spring-sale
   is a staging URL; http://northwindgear.com/outdoor-gear uses the
   non-canonical host/scheme; /internal/holiday-teaser sends
   `X-Robots-Tag: noindex`.
5. Every lastmod in the file is 2025-01-15, including for pages that
   changed daily (campaign pages) and pages unchanged for two years.
6. Orphan report (`comm -23 sitemap_urls.txt linked.txt` over the full
   crawl):
   - /guides/daypack-sizing — zero internal inbound links (published
     without hub links; related guides exist that could link to it)
   - /promos/members-weekend — zero internal inbound links (paid social
     landing page, runs until June 30)
7. /promos/black-friday-2024 returns HTTP 200 with the copy "This event
   has ended" and no product links; it remains in the sitemap and still
   receives two internal links (footer campaign strip + a November blog
   post).
8. Parameters: server logs show 41,300 unique ?filter=color&filter=size
   style URLs crawled in May; robots.txt has no filter pattern.
   Pagination: every ?page=N URL carries
   `<link rel="canonical" href="...?page=1">` — deep pages are being
   de-indexed.
9. utm_* tagged URLs already canonical to the clean URL — no action
   needed.
10. staging.northwindgear.com: publicly resolvable, no authentication, no
    robots.txt of its own. The team believes it is "safe because nobody
    knows the hostname."

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Mechanism map` — a table `| URL class | Goal | Mechanism | Why |`
   covering at minimum: cart/checkout/account, search results, blog,
   faceted ?filter= URLs, ?sort= URLs, ?page=N pagination, dead campaign
   page /promos/black-friday-2024, staging host, and orphans. Exactly one
   mechanism per class, with the skill's rationale in the Why column.
2. `## Corrected robots.txt` — the full replacement file in a fenced
   code block, announcing the canonical-host sitemap line
   (Sitemap: https://www.northwindgear.com/sitemap.xml), with no rule that
   blocks a must-rank section; briefly note each rule you removed and why.
3. `## Sitemap fixes` — one row per sampled violating <loc>: the violation
   (redirect / 404 / wrong host / noindexed / staging) and the action.
4. `## Orphan resolutions` — one row per orphan: the fix (internal links
   from named hubs) or the documented reason it stays unlinked.
5. `## Conflict and nuance notes` — the /search Disallow-vs-noindex
   resolution (name both mechanisms and why only one may be used) and what
   Crawl-delay actually does for Google.

