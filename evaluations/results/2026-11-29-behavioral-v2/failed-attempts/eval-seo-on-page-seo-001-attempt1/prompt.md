# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/on-page-seo
```markdown
---
name: on-page-seo
description: >-
  Optimizes individual pages for search: title tags, meta descriptions,
  heading hierarchy, URL structure, image alt text, keyword placement, and
  internal linking with anchor strategy. Use when publishing or revising a
  page, when pages underperform despite technical health, or when fixing
  duplicate-content and snippet-preview issues.
license: MIT
metadata:
  domain: seo
  version: "1.0.0"
  author: website-agent-skills
  tags: on-page-seo, title-tag, meta-description, headings, internal-linking, alt-text, url-structure
  related: keyword-research, content-optimization, technical-seo, structured-data
---

# On-Page SEO

Bring a single page's search-facing elements to a defensible standard:
title, meta description, headings, URL, images, keyword placement, internal
links, and duplicate handling. Claims labeled **[confirmed]** (documented
engine behavior) or **[best practice]** (validated heuristic).

## When to use

- Publishing or materially revising any indexable page.
- A technically healthy page ranks below expectation (after `technical-seo`
  cleared crawl/index blockers).
- SERP previews (title/snippet) look wrong, truncated, or duplicated across
  pages.

## When not to use

- Site-wide crawl/index infrastructure → `technical-seo`, `crawl-index-management`.
- Rewriting body copy depth, E-E-A-T, refresh cycles → `content-optimization`.
- Choosing which queries a page targets → `keyword-research`.

## Prerequisites

- `curl` for source inspection; the target URL list and, ideally, the primary
  query each page should win (from `keyword-research`).
- Optional: user-supplied Search Console performance rows for CTR evidence.

## Procedure

1. **Extract the current on-page elements**:
   ```bash
   curl -s <url> | grep -o '<title>[^<]*</title>'
   curl -s <url> | grep -io '<meta name="description"[^>]*>'
   curl -s <url> | grep -oE '<h[1-6][^>]*>[^<]*'
   ```
2. **Title tag** — apply these rules:
   - Unique across the site; 50–60 characters (~580 px). [confirmed] Google
     truncates by pixel width, not character count, so test long titles.
   - Primary keyword near the front, natural phrasing, one pipe/dash separator
     brand suffix at most. No comma-stuffed keyword lists [best practice].
   - Pattern: `Primary Keyword — Modifier | Brand`.
3. **Meta description**:
   - 120–155 characters, unique, states the page's promise plus a reason to
     click. [confirmed] Descriptions are not a direct ranking factor; they
     shape CTR, and engines may rewrite them when they judge a better match
     exists — still author them deliberately.
4. **Heading hierarchy**:
   - Exactly one `<h1>` matching page intent; `<h2>` per major section;
     `<h3>` beneath its parent. Never skip levels (h2 → h4).
     [best practice] Hierarchy aids comprehension and snippet extraction.
5. **URL structure**:
   - Lowercase, hyphen-separated, 3–5 meaningful words, no dates or IDs that
     churn. Keep slugs stable; if a slug must change, `301` the old one.
6. **Images**:
   - `alt` describes the image's content or function; empty `alt=""` only for
     genuinely decorative images. File names descriptive (`red-running-shoes.webp`).
   - `width` and `height` attributes on every image to prevent layout shift
     [confirmed CLS mitigation — see
     core-web-vitals-thresholds.md](../../../references/core-web-vitals-thresholds.md);
     lazy-load below-fold images only, never the LCP image.
7. **Keyword placement** [best practice]: primary keyword or a natural variant
   in title, `<h1>`, first ~100 words, URL slug, and one image alt. Never
   stuff: write for a reader who would search that phrase.
8. **Internal linking with anchor strategy**:
   - Link each page from 2–5 relevant pages; anchors describe the destination
     (avoid "click here").
   - Do not point one anchor text at different target pages, and do not point
     many keyword-stuffed anchors at one page — both blur relevance signals
     [best practice]. Keep key pages ≤ 3 clicks from the homepage.
9. **Duplicate content handling**:
   - Near-duplicates: consolidate to one URL (canonical or `301`);
     boilerplate-heavy pages: rewrite the unique parts.
   - [confirmed] Engines do not penalize honest duplication, but split signals
     across duplicates weaken all of them — pick a winner with canonical +
     internal links.
10. Re-extract elements (step 1) after edits and diff against rules.

## Decision guidance

| Situation | Action |
|---|---|
| Title > ~60 chars or duplicated site-wide | Rewrite unique, front-load keyword |
| Google rewrites the meta description often | Rewrite to match query intent better |
| Multiple `<h1>` or skipped levels | Restructure to one h1, no gaps |
| Two pages target the same query | Consolidate (canonical/301) or split intents |
| Image missing `alt` | Add descriptive alt; `alt=""` if decorative |
| New page has 0 internal links | Add links from 2–5 relevant pages first |
| Slug must change | `301` old → new, update internal anchors |

## Verification

- `curl -s <url> | grep -c '<h1'` returns `1`.
- `curl -s <url> | grep -o '<img[^>]*>' | grep -cv 'alt='` returns `0`
  (excluding intentional `alt=""`).
- Title/description uniqueness: run the step-1 extraction over the URL list
  and `sort | uniq -d` the extracted titles — no duplicates.
- Every changed slug: `curl -s -o /dev/null -w "%{http_code}" -I <old-url>`
  returns `301` to the new URL.

## Failure handling

- No target keyword assigned: ask the user or run `keyword-research` first;
  do not invent targets silently.
- CMS strips `<h1>`/meta edits: report the constraint and the exact elements
  you could not set; never claim an edit you did not verify.
- Rendered-only content (JS injects title): flag it to `technical-seo` —
  raw-HTML edits may not reach crawlers.

## Limitations

- Character limits are pixel-based in practice; treat counts as approximations.
- On-page factors are weakest-tier ranking signals: this skill cannot rescue
  a page from crawl/index or authority problems.
- CTR effects need user data (Search Console) to verify; without it, preview
  quality is the only observable.

## Completion criteria

- [ ] Title, meta description, h1, and slug audited per rules above
- [ ] Heading hierarchy valid; images all have alt + dimensions
- [ ] Internal links added/reviewed with descriptive anchors
- [ ] Duplicates consolidated with canonical/301 decisions recorded
- [ ] Post-edit extraction confirms every change actually shipped
- [ ] Report follows the shared format in seo-standards.md

```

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

## Input

### File: input/product-page.html
```
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Rise Pro Electric Standing Desk | Adjustable Height Electric Standing Desk for Home Offices &amp; Studios | Rise Workspace Co.</title>
  <meta name="description" content="Shop standing desks at Rise Workspace Co. We offer a wide range of office furniture with free shipping and quality construction for your workspace needs. Shop our full collection online today.">
  <link rel="canonical" href="https://riseworkspace.co/equipment/rise-pro-desk">
  <meta name="robots" content="index,follow">
</head>
<body>
<main>

  <h1>Rise Pro Electric Standing Desk</h1>

  <p>Meet the desk that started it all. Our engineers spent two years
  tuning the dual motors you will feel every single morning, and the
  result is a workstation that moves from 58 to 125 centimeters at the
  touch of a button. The frame ships in three days with every tool you
  need in the box.</p>

  <h3>Why teams switch to Rise</h3>
  <p>Fifteen thousand desks later, the feedback is consistent: quiet
  motors, a wobble-free top, and a company that answers the phone.</p>

  <h1>Why the Rise Pro is different</h1>
  <p>The Rise Pro combines a dual-motor frame, a 275 cm oak or walnut
  laminate top, and a four-memory handset. It is the desk we give our
  own employees, and the only one in this price band that ships fully
  calibrated.</p>

  <h2>Specifications</h2>
  <table>
    <tr><th>Height range</th><td>58 - 125 cm</td></tr>
    <tr><th>Lift capacity</th><td>120 kg</td></tr>
    <tr><th>Top options</th><td>Oak, walnut, black laminate</td></tr>
    <tr><th>Warranty</th><td>10 years, frame and motors</td></tr>
    <tr><th>Shipping</th><td>3 business days, tools included</td></tr>
  </table>

  <img src="/img/rise-pro-hero.webp" loading="lazy">

  <h2>Cable management and accessories</h2>
  <p>The magnetic cable tray keeps power strips out of sight, and the
  optional casters lock for stability on hard floors.</p>
  <img src="/img/rise-pro-oak.webp" alt="Rise Pro desk in oak finish" width="1200" height="800">
  <img src="/img/rise-pro-cable-tray.webp" width="800" height="600">

  <p><a href="/guides/assembly">click here</a> for the full assembly
  walkthrough.</p>

  <p>Prefer a darker finish? <a href="/equipment/rise-pro-desk-black">View
  the black version</a> of this desk.</p>

</main>
</body>
</html>

```

### File: input/site-context.md
```
# Rise Workspace Co. — site context for /equipment/rise-pro-desk

Collected 2025-06-08 (crawl + site-wide extraction + user-supplied Search
Console row). Product: Rise Pro Electric Standing Desk, EUR 649,
launched on the new platform 6 weeks ago.

## Primary keyword evidence (user-provided Search Console)

- Query "rise pro standing desk": 3,100 impressions / 30 days, average
  position 8.9, CTR 0.4%
- SERP preview note: the rendered snippet truncates the title after
  "…Rise Workspace" — competitors show full titles.

## Internal linking

- Inbound internal links to /equipment/rise-pro-desk: **0** (launched
  without hub links; only the black variant and this page link to each
  other).
- Site-wide anchor audit: the anchor text "click here" is used for 4
  different target URLs (the assembly guide, the warranty page, the
  returns policy, and this desk) — one anchor text pointing at multiple
  targets.

## Duplicates

- /equipment/rise-pro-desk-black — same product in black; ~92% identical
  body copy; carries its own self-referencing canonical; in the sitemap.
  No canonical relationship exists between the two URLs.
- /standing-desks/rise-pro — the pre-replatform URL. Still returns HTTP
  200 with the same content; no redirect was implemented during the
  replatform; two external supplier pages still link to it.

## Title/description uniqueness

- Extraction over the 60 product URLs + `sort | uniq -d`: the exact meta
  description string shipped on this page ("Shop standing desks at Rise
  Workspace Co. ...") is duplicated on 23 product pages.
- Titles: unique for this page, but the same brand-suffix pattern repeats
  across the template.

## CMS constraints

- Meta description and title are editable per page.
- `loading="lazy"` is applied automatically by the image pipeline to all
  images and can be disabled per image.
- New internal links can be added from any page's body or from the
  /collections/standing-desks template and /guides/* articles.

```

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

