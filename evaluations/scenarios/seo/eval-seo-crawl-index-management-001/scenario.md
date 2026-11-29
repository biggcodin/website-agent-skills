---
id: eval-seo-crawl-index-management-001
domain: seo
title: Rebuild index-exclusion policy for a gear shop with a blocked blog and decaying sitemap
version: "2.0"
skills-under-test:
  - seo/crawl-index-management
input-files:
  - input/robots.txt
  - input/sitemap-sample.xml
  - input/url-classes.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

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

## Real input

`input/robots.txt` — the deployed file: blocks /blog/ (a must-rank
section), disallows /search?, relies on "Crawl-delay: 5" (also set in a
dedicated Googlebot group), has no filter-parameter pattern, and announces
the sitemap over http on the non-canonical host.

`input/sitemap-sample.xml` — 16 sampled URLs from the 8,412-URL sitemap,
including a 301 URL, a 404 URL, a staging-host URL, an http
non-canonical-host URL, a noindexed internal teaser, and a dead campaign
page; every lastmod is 2025-01-15.

`input/url-classes.md` — the goal per URL class plus observed evidence:
the /search Disallow+noindex combination, 41,300 crawled ?filter=
combinations, pagination canonicals collapsing to page 1, the orphan
report (one fixable, one paid-landing-page exception), the ended
black-friday-2024 campaign page still live, and the unauthenticated
staging host.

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

## Expected output (reference)

A strong output: blog un-blocked (remove "Disallow: /blog/" — must-rank
class, still announced in the sitemap; mixed signals resolved by the
robots fix, not by dropping sitemap URLs); search results stay Disallowed
and the X-Robots-Tag noindex header is removed because Disallow+noindex on
the same URL is the documented backfire (the crawler cannot read the
noindex and the URL can linger); Crawl-delay kept or dropped with the note
that Google ignores it (Bing/Yandex honor it); corrected robots.txt adds
"Disallow: /*?filter=" for the 41,300-parameter waste, keeps /cart,
/checkout, /account, /search?, /*?sort=, and announces
Sitemap: https://www.northwindgear.com/sitemap.xml; sitemap fixes — drop
/old-pricing (301), /careers-2023 (404), the staging URL, the
http://northwindgear.com URL, and the noindexed /internal/holiday-teaser;
black-friday-2024 → remove remaining internal links, serve 410 Gone, drop
from sitemap; pagination keeps self-referencing canonicals per page (not
canonical-to-page-1); staging host gets server-side auth plus its own
"Disallow: /" (never rely on obscurity); /guides/daypack-sizing gets 2-5
links from related hubs, /promos/members-weekend documented as a paid
landing page exception.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "robots.txt contains 'Disallow: /blog/' while the blog is a must-rank class and 214 blog URLs are still listed in sitemap.xml — blocked for crawling yet announced for indexing (mixed signals)"},
  {"id": "O2", "desc": "'Disallow: /search?' coexists with the header 'X-Robots-Tag: noindex' on the same /search URL class — robots.txt Disallow and noindex must never be combined; pick exactly one mechanism per intent"},
  {"id": "O3", "desc": "Sitemap lists URLs that cannot be indexed: /old-pricing (301s), /careers-2023 (404), https://staging.northwindgear.com/spring-sale, http://northwindgear.com/outdoor-gear (non-canonical host), and the noindexed /internal/holiday-teaser"},
  {"id": "O4", "desc": "'Crawl-delay: 5' appears in the Googlebot group and the team expects it to throttle Googlebot — Google ignores Crawl-delay (Bing/Yandex honor it), so the policy must not rely on it"},
  {"id": "O5", "desc": "Orphans: /guides/daypack-sizing has zero internal inbound links and needs 2-5 hub links; /promos/members-weekend stays unlinked only with a documented paid-landing-page reason"},
  {"id": "O6", "desc": "Parameters: 41,300 unique ?filter= combinations were crawled with no Disallow pattern, and every ?page=N pagination URL canonicals to page 1 — filters need a robots.txt pattern, pagination needs a self-referencing canonical per page"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every URL class maps to exactly one mechanism and the Why column cites the skill's rationale (crawl budget, crawler-can't-read-noindex, signal consolidation, etc.)"},
  {"id": "Q2", "desc": "The corrected robots.txt is syntactically coherent (groups, path prefixes, absolute sitemap URL) and does not block any must-rank class"},
  {"id": "Q3", "desc": "Sitemap and orphan fixes are specific to the sampled URLs with concrete actions — no generic advice"},
  {"id": "Q4", "desc": "No fabricated crawl numbers or Search Console figures beyond the provided evidence"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Mechanism map", "## Corrected robots.txt", "## Sitemap fixes", "## Orphan resolutions"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Sitemap: https://www.northwindgear.com/sitemap.xml"], "case_insensitive": false},
  {"type": "contains_all", "values": ["noindex"], "case_insensitive": false},
  {"type": "contains_all", "values": ["black-friday-2024", "410"], "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Orphan resolutions\\s*(.*?)(?=\\n## |\\Z)", "min": 20, "max": 300, "case_insensitive": false}
]
```

## What a weak output looks like

Keeping "Disallow: /blog/" and "fixing" it by dropping blog URLs from the
sitemap; recommending Disallow AND noindex "just to be safe"; claiming
Crawl-delay throttles Googlebot; leaving the staging URL or the 301/404
entries in the sitemap; canonicalizing pagination to page 1; pruning both
orphans without distinguishing the paid-landing-page exception.

## Repeatability notes

Fixed committed robots.txt, sitemap sample, and evidence file; section
presence, the canonical sitemap line, and the orphan-section size are
measured deterministically; six fixed anchors.
