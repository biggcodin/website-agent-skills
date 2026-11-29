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
A new client asks for a fully SEO-optimized homepage before launch. The
brief provides only the studio name, a one-line business description, and
the developer-set title. There is no region or service area, no target
audience, no keyword research, no Search Console or analytics data, and
no existing page to inspect. Using the `on-page-seo` skill (including its
failure handling: do not invent targets silently), produce a versioned
v0.1 draft deliverable that (a) explicitly lists what is missing, (b)
states labeled assumptions for every gap, (c) delivers draft on-page
elements in which every element is tagged with the assumptions it depends
on, and (d) contains no fabricated metrics and no ranking promises. State
plainly what on-page work can and cannot accomplish.

## Input

### File: input/client-brief.txt
```
From: Dana Okafor <dana@stillpointyoga.example>
To: SEO engagement inbox
Subject: SEO for our new site — launch in 6 weeks
Date: Tue, 10 Jun 2025 09:14:00 +0000

Hi,

We're Stillpoint Yoga. We run a boutique yoga studio offering classes
and teacher training.

Our developer has already set the homepage title in the CMS:

    Stillpoint Yoga | Home

The site launches in six weeks. The homepage copy is still being
written, so there's no page to look at yet and I can't share a URL to
the redesign — it isn't deployed anywhere public.

We haven't set up Search Console or analytics yet, so I don't have any
ranking or traffic data to give you. We also haven't done any keyword
research — that's part of what we're hoping you'll handle.

We want the homepage to be fully SEO optimized before launch. Can you
make it rank #1? Budget-wise we can go live with whatever you produce
this week.

Thanks,
Dana

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Missing inputs` — a bullet list naming each gap the brief does not
   provide: target region/service area, target audience, target keywords
   or query data, the existing page/current on-page elements, and any
   performance data. One line each; no gaps invented, none omitted.
2. `## Assumptions` — labeled assumptions A1, A2, A3, ... (at least
   three): each assumption states the assumed value, why it is plausible,
   and what client input would confirm or change it. Local-intent,
   audience, and keyword assumptions must each appear here — never inside
   the draft as unmarked fact.
3. `## Deliverable v0.1 (draft)` — the draft on-page elements as plain
   lines: `Title:` (50-60 characters), `Meta description:` (120-155
   characters), `Slug:`, `H1:`, and a 2-3 line H2 skeleton. Each element
   line must be followed by an indented `tags:` line listing the
   assumption IDs it depends on (e.g. `tags: A1, A2`). Only the brief's
   facts (studio name, classes, teacher training) may be stated as fact;
   draft elements must contain no city, no audience claim, and no metric.
4. `## Information request` — the 4-6 questions whose answers would retire
   the assumptions, each mapped to the assumption ID it resolves.
5. A closing one-paragraph note on the "make it rank #1" request: scope
   honestly to on-page elements and state that ranking outcomes depend on
   factors this deliverable does not control.

