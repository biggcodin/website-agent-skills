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
   - Pass Google's Who / How / Why test [heuristic published by Google's
     Search Central guidance; method framing adapted from
     AgriciDaniel/claude-seo, MIT]: Who wrote it (byline + credentials),
     How it was made (process, testing, sources), Why it exists (helpful
     purpose vs. search-engine-first). A page failing any leg gets the
     missing signal added before refresh.
6. **Measure and treat thin content.** Word count (text only, scripts/boilerplate
   stripped):
   ```bash
   curl -s <url> | python3 -c "import sys,re,html; t=sys.stdin.read(); \
     t=re.sub(r'<(script|style|nav|footer)[^>]*>.*?</\1>','',t,flags=re.S|re.I); \
     t=re.sub(r'<[^>]+>',' ',t); print(len(html.unescape(t).split()))"
   ```
   Below ~300 words with no unique value (data, tool, media, decision help)
   = thin candidate [heuristic]. Per-type topical coverage floors [best
   practice, adapted from AgriciDaniel/claude-seo quality gates, MIT —
   floors, not targets]: homepage ~500; service page ~800; blog guide
   ~1,500; product page ~400; location page ~500–600, with a majority of
   unique (non-templated) content. Also flag visible-but-hidden main text:
   `curl -s <url> | grep -nE 'display:\s*none|visibility:\s*hidden'` —
   content hidden outside accordion/collapsed regions is a cloaking-risk
   finding. Action: expand with gaps from step 3, or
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
