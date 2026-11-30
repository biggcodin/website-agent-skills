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
   - Content checks before publishing [best practice, adapted from
     AgriciDaniel/claude-seo sitemap tooling, MIT]: no cross-host URLs,
     no duplicates, no session/token parameters in URLs, `lastmod` in
     valid W3C datetime format, no nested sitemap-index inside a URL set.
   - `<priority>` and `<changefreq>` are ignored by Google [confirmed] —
     do not present them as ranking levers.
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
8. **Submit changed URLs to non-Google engines via IndexNow** [confirmed
   protocol, method adapted from AgriciDaniel/claude-seo, MIT]:
   - Place the key in `/<key>.txt` at the site root (body = the key, 8–128
     chars; 32+ recommended); the engine fetches it once to prove host
     ownership. Verify the file is published before submitting — a missing
     or wrong key silently rejects every later submission.
   - POST changed URLs (same host only) to `https://api.indexnow.org/indexnow`
     with the key; spec caps a batch at 10,000 URLs per request.
   - Participants: Amazon, Bing, Naver, Seznam.cz, Yandex, Yep.
     **Google does not participate** — never present IndexNow as a Google
     indexing lever. Microsoft Copilot citability draws from the Bing
     index, so IndexNow ingestion is the submission path for it (see
     `geo-technical`).
9. Verify end-to-end per the shared standard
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
