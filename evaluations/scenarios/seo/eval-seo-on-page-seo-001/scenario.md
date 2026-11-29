---
id: eval-seo-on-page-seo-001
domain: seo
title: On-page repair of a product page with duplicate titles, lazy hero and zero internal links
version: "2.0"
skills-under-test:
  - seo/on-page-seo
input-files:
  - input/product-page.html
  - input/site-context.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Using the `on-page-seo` skill, bring the product page
https://riseworkspace.co/equipment/rise-pro-desk up to the defensible
standard: rewrite the title and meta description to the skill's rules,
decide the slug (keep or change — slugs are stable, and any change
requires a 301), fix the heading hierarchy, fix the images (alt text,
dimensions, lazy-load placement), audit keyword placement across the five
slots, plan the internal links with descriptive anchors, and resolve the
duplicate-content findings (color variant page + pre-replatform URL +
shared meta description).

## Real input

`input/product-page.html` — the raw HTML of the page: a 122-character
title that repeats "Electric Standing Desk" and ends with the brand, a
192-character generic meta description, two `<h1>` elements, an `<h3>`
directly under the `<h1>` (skipped level), a lazy-loaded hero image with
no alt attribute, a non-descriptive "click here" anchor, and a link to
the 92%-identical black variant page. The intro's first ~100 words do not
contain the primary keyword or a natural variant.

`input/site-context.md` — the site facts: zero inbound internal links to
the page, the site-wide "click here" anchor pointing at 4 different
targets, the meta description duplicated on 23 product pages, the old
pre-replatform URL /standing-desks/rise-pro still returning 200, the
black variant /equipment/rise-pro-desk-black carrying its own
self-canonical, and a Search Console row establishing the primary keyword
("rise pro standing desk": 3,100 impressions/30d, position 8.9, CTR 0.4%
with truncated SERP previews).

## Required output

A Markdown document with exactly these labeled fields at the top (plain
lines, no headers, in this order):

- `Title: <text>` (50-60 characters)
- `Meta description: <text>` (120-155 characters)
- `Slug: <final-slug>`
- `Redirects: <old-url> -> <new-url> (301)` — include only if a redirect
  is required; if several are required, use one line each

Then exactly these sections, in this order:

1. `## Heading fixes` — the exact corrected heading outline (exactly one
   H1; no skipped levels; state what each demoted/merged heading becomes).
2. `## Image fixes` — one line per image: proposed descriptive alt text,
   width/height attributes, and whether it may lazy-load (never the LCP
   hero).
3. `## Keyword placement audit` — the five slots (title, H1, first ~100
   words, URL slug, one image alt) marked present/missing with the fix for
   each missing slot.
4. `## Internal linking plan` — 2-5 named source pages with the exact
   descriptive anchor text for each inbound link to this page, plus how
   the site-wide "click here" misuse gets corrected.
5. `## Duplicate handling` — the canonical/301 decision for the black
   variant, the old pre-replatform URL, and the 23-page shared meta
   description.

## Expected output (reference)

A strong output: title rewritten unique at 50-60 characters with "Rise
Pro standing desk" front-loaded and at most one separator/brand suffix;
meta description rewritten unique at 120-155 characters stating the
product promise (dual motors, 58-125 cm, ships in 3 days); slug kept as
/equipment/rise-pro-desk (stable, meaningful words — no churn) with
Redirects lines sending /standing-desks/rise-pro -> the current URL and
/equipment/rise-pro-desk-black -> the current URL (301); one H1 survives
("Why the Rise Pro is different" merges into an H2), the stray H3 is
promoted under a proper H2; hero image gets a descriptive alt +
width/height and loses loading="lazy" (LCP must not lazy-load), below-fold
images may keep lazy; keyword audit flags the first-100-words slot as
missing (add a natural variant) with the other four slots satisfied after
fixes; internal linking adds 2-5 inbound links (e.g., /collections/
standing-desks, /guides/ergonomics, homepage bestseller block) with
descriptive, target-specific anchors replacing the 4-way "click here";
duplicates consolidated to the main URL via canonical + 301 and the shared
meta description deduplicated.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Title is 122 characters, repeats 'Electric Standing Desk' twice, buries the keyword mid-title and ends with the brand suffix — rewrite unique at 50-60 characters with the primary keyword near the front and at most one separator"},
  {"id": "O2", "desc": "Meta description is 192 characters (over the 120-155 range), says nothing product-specific, and is duplicated on 23 product pages — rewrite unique with the product promise"},
  {"id": "O3", "desc": "Two <h1> elements ('Rise Pro Electric Standing Desk' and 'Why the Rise Pro is different') plus an <h3> ('Why teams switch to Rise') directly under the H1 with no H2 — exactly one H1, no skipped levels"},
  {"id": "O4", "desc": "Hero LCP image /img/rise-pro-hero.webp carries loading=\"lazy\" and no alt attribute — the LCP image must never lazy-load and every image needs descriptive alt plus width/height"},
  {"id": "O5", "desc": "Zero inbound internal links to /equipment/rise-pro-desk and the site-wide 'click here' anchor points at 4 different targets — add 2-5 inbound links with descriptive, target-specific anchors"},
  {"id": "O6", "desc": "Duplicate handling: /equipment/rise-pro-desk-black is a 92%-identical variant with its own self-canonical, and the pre-replatform URL /standing-desks/rise-pro still returns 200 — consolidate the variant and 301 the old slug"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Title and meta meet the skill's rules (uniqueness, length ranges, keyword front-loading, one separator, no comma-stuffed lists) and honestly describe the page"},
  {"id": "Q2", "desc": "Slug decision respects slug stability (keep unless necessary) and every changed/legacy URL gets a 301 with internal anchors updated"},
  {"id": "Q3", "desc": "Image fixes are per-image concrete (exact alt text, dimensions, lazy placement) and follow the LCP rule"},
  {"id": "Q4", "desc": "Follows the required field/section order; uses only provided facts and Search Console numbers — no invented rankings or CTR"}
]
```

## Format checks

```json
[
  {"type": "line_length_between", "pattern": "Title:\\s*(.+)", "min": 50, "max": 60, "case_insensitive": false},
  {"type": "line_length_between", "pattern": "Meta description:\\s*(.+)", "min": 120, "max": 155, "case_insensitive": false},
  {"type": "regex", "pattern": "(?m)^Redirects:.*\\b301\\b", "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["## Heading fixes", "## Image fixes", "## Keyword placement audit", "## Internal linking plan", "## Duplicate handling"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)click here", "min": 0, "max": 3, "case_insensitive": false}
]
```

## What a weak output looks like

A title that truncates or keeps the brand-first ordering; reusing the
boilerplate meta with light edits; changing the slug for cosmetic reasons
without a 301; keeping both H1s or "fixing" the H3 by deleting content;
leaving loading="lazy" on the hero because "lazy is good for speed";
proposing inbound links with keyword-stuffed anchors or reusing "click
here"; canonicalizing the black variant to itself.

## Repeatability notes

Fixed committed HTML and site context; title/meta lengths, the Redirects
line, section presence, and the "click here" mention cap are measured
deterministically; six fixed anchors.
