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

### SKILL: seo/content-optimization
```markdown
---
name: content-optimization
description: >-
  Aligns existing page content with search intent and strengthens quality
  signals: scanning-friendly structure, E-E-A-T evidence (author, sources,
  first-hand experience), content gap analysis against competing results,
  refresh procedures, and thin-content identification. Use when a page
  ranks weakly despite on-page basics, when refreshing dated content, or
  when auditing a content library for pruning and consolidation.
license: MIT
metadata:
  domain: seo
  version: "1.0.0"
  author: website-agent-skills
  tags: content-optimization, search-intent, e-e-a-t, content-gap-analysis, content-refresh, thin-content
  related: on-page-seo, keyword-research, aeo-content, seo-audit
---

# Content Optimization

Improve the substance of an existing page so it satisfies the query intent
better than competing results, and decide which pages to refresh, merge, or
prune. Anti-spam constraint: no keyword stuffing, hidden text, or
auto-generated filler — all are spam-policy violations [confirmed].

## When to use

- A page ranks on page 2–3 and on-page basics (`on-page-seo`) are already
  clean.
- Content is dated (facts, screenshots, prices, years) or outranked by
  visibly fresher pages.
- A library-wide audit needs thin/decaying content flagged for refresh,
  merge, or removal.

## When not to use

- Choosing targets/intents → `keyword-research`.
- Titles, headings order, anchors only → `on-page-seo`.
- Making passages extractable for AI answers → `aeo-content`, `geo-content`.

## Prerequisites

- Target URL and its assigned cluster/intent (from `keyword-research`).
- `curl` for fetching current content; optionally a rendered-DOM fetch.
- Optional: user-provided Search Console rows for the page.

## Procedure

1. **Establish the intent/format benchmark.** Identify the top 3 ranking
   pages for the head query (manual SERP check or user data) and pull their
   outlines:
   ```bash
   curl -s https://competitor.com/page | grep -oE '<h[1-3][^>]*>[^<]*' | sed -E 's/<[^>]+>//' 
   ```
   Record their result type: guide, comparison, tool page, list, product.
2. **Check intent alignment first.** If the SERP shows guides and the target
   page is a product page (or vice versa), no amount of polishing fixes the
   mismatch — re-map the query in `keyword-research` and proceed only if the
   type matches.
3. **Run a gap analysis.** Build a three-column outline table (this page h2
   vs top-3 h2s). Topics covered by 2–3 competitors but absent locally are
   candidate gaps; a gap is real only if it serves the searcher's task, not
   word-count symmetry.
4. **Restructure for scanning** [best practice]:
   - First paragraph answers the query in 2–3 sentences; detail follows
     (inverted pyramid).
   - Paragraphs ≤ 4 rendered lines; one idea each; descriptive `<h2>`/`<h3>`
     that state the section's claim.
   - Steps as ordered lists, features/comparisons as tables, definitions in
     one sentence.
5. **Strengthen E-E-A-T signals** — make quality *visible*:
   - Named author with a real bio page (credentials, role), linked from the
     article; `<a rel="author">` or an author block.
   - Visible publication date and an honest "Updated" date changed only on
     substantive edits.
   - Cited primary sources: link out to data/standards you relied on
     [best practice: citing quality sources does not leak ranking].
   - First-hand experience evidence: your own photos, test data, screenshots,
     methodology — the "experience" competitors cannot copy.
6. **Measure and treat thin content.** Word count (text only, scripts/boilerplate
   stripped):
   ```bash
   curl -s <url> | python3 -c "import sys,re,html; t=sys.stdin.read(); \
     t=re.sub(r'<(script|style|nav|footer)[^>]*>.*?</\1>','',t,flags=re.S|re.I); \
     t=re.sub(r'<[^>]+>',' ',t); print(len(html.unescape(t).split()))"
   ```
   Below ~300 words with no unique value (data, tool, media, decision help)
   = thin candidate [heuristic]. Action: expand with gaps from step 3, or
   merge into a stronger page, or `noindex`/prune if it serves no query.
7. **Refresh procedure** (order matters):
   1. Re-verify every fact, price, date, and outbound link.
   2. Add what changed in the world since publication (new sections/gaps).
   3. Fix structure per step 4; add evidence per step 5.
   4. Keep the URL; never refresh into a new slug.
   5. Update the visible "Updated" date only because the content actually
      changed. Backdating is a spam-policy violation [confirmed].
8. **Deliverables**: before/after outline table, gap list with dispositions,
   and the standard report per [seo-standards.md](../../../standards/seo-standards.md).

## Decision guidance

| Situation | Action |
|---|---|
| Intent/format mismatch with SERP | Re-map query, don't polish the wrong type |
| Real gap (competitors cover it, users need it) | Add a section with sources |
| Gap only filler would close | Skip it; density beats length |
| Thin page with an overlapping stronger page | Merge + `301`, re-point anchors |
| Thin page with no overlap, no queries | Prune or `noindex` |
| Facts correct but page "feels" dated | Refresh evidence + add current-year substance |
| Competitor has a table/tool we can't match | Beat it on verdict, summary, and clarity |

## Verification

- Word-count command returns a stable, non-thin count after edits.
- Outline diff shows gaps closed and no orphaned headings (no skipped levels).
- Every new claim has a visible source link or first-hand evidence.
- Search Console (if provided): impressions for the page's queries trend up
  over 4–8 weeks; record baseline and re-check date in the report.

## Failure handling

- Can't identify top-3 competitors (no SERP access): optimize against the
  user's stated intent only and mark gap analysis "not performed".
- CMS hides publish dates: flag as a visibility finding, don't fabricate.
- Page is JS-rendered: fetch the rendered DOM or report "content not
  verifiable in raw HTML" and route to `technical-seo`.

## Limitations

- Quality signals are informational; engines do not publish a measurable
  E-E-A-T score — treat all E-E-A-T items as best-practice visibility work.
- Word-count thresholds are heuristics; a 4,000-word page can be thin if it
  says nothing unique.
- Ranking effects lag content changes by weeks and depend on factors this
  skill does not control (authority, competition).

## Completion criteria

- [ ] Intent/format match confirmed against live SERP evidence
- [ ] Gap analysis table produced with dispositions
- [ ] Structure, authorship, dates, and sources visible on the page
- [ ] Thin-content decision made for every low-value page touched
- [ ] Refreshes kept URLs stable with honest updated dates
- [ ] Baseline + re-check plan recorded per the shared reporting standard

```

## Task
Optimize the provided blog draft using the `on-page-seo` and
`content-optimization` skills. Produce the on-page elements a search
engine sees first (title, meta description, heading outline) and a revised
body that removes keyword stuffing while keeping every factual claim from
the original.

## Input

### File: input/blog-draft.md
```
# My thoughts on running

I have been selling running gear for eleven years now and I wanted to
write down some of the things I tell customers every day when they come
into the shop and ask me what they should buy before their next big race
season starts in spring.

The best running shoes are not always the most expensive ones. The best
running shoes are the ones that fit your foot shape and your gait. When
people ask me about the best running shoes I always ask them first how
many kilometers they run per week, because the best running shoes for
someone running 60km are different from the best running shoes for
someone who runs twice a month.

This season we have four models I recommend. The AlphaGlide 3 is for
road runners and costs 129 dollars. The TrailFox 2 has a gore-mesh upper
and costs 119 dollars. The CloudStep is our budget option at 89 dollars
and the AeroRacer is for tempo days at 149 dollars. All of them come
with a 30-day return window if the fit is not right.

So if you are looking for the best running shoes come by the shop and
we will find the best running shoes for you together.

```

## Required output
A Markdown document with exactly these fields at the top (plain lines, no
headers, in this order):

- `Title: <text>` (50-60 characters)
- `Meta description: <text>` (140-160 characters)
- `Slug: <url-slug>`

Then the revised article in Markdown: exactly one `# H1`, at least two
`## H2` sections, and the body copy de-stuffed (the exact phrase "best
running shoes" at most 2 times overall).

