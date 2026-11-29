# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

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
Using the `content-optimization` skill, plan and specify the refresh of the
existing guide page `/guides/home-ev-charger-installation` on ampbolt.com.
On-page basics (title/meta/headings) are owned by a separate workstream —
this engagement is the content track only. You must:

1. Confirm intent/format against the SERP benchmark (guide vs guide, or flag
   a re-map).
2. Run the gap analysis against the top-3 outlines and give a disposition
   for every candidate gap (including ones that only filler would close).
3. Produce a revised outline restructured for scanning (inverted pyramid,
   claim-stating headings, lists/tables where the skill demands them).
4. Specify the E-E-A-T fixes and the thin-content decision.
5. Give the ordered refresh plan, keeping the URL stable and the updated
   date honest, and close with the baseline + re-check plan.

## Input

### File: input/page-current.md
```
# Extract: https://ampbolt.com/guides/home-ev-charger-installation

Crawl metadata (fetched 2025-06-10, raw HTML, boilerplate stripped):

- Text-only word count: **286 words**
- Author byline as rendered: "Posted by admin on June 4, 2022"
- Date widget as rendered: "Updated: March 2025"
- Images on page: 0
- Outbound links on page: 0
- Search Console (user-provided, last 90 days): 1,180 impressions/month,
  average position 21, CTR 0.6%
- Note: title tag and meta description are being handled by the on-page
  workstream; out of scope here.

---

Page content as served:

# EV Charging Info — Amp + Bolt

Posted by admin on June 4, 2022
Updated: March 2025

At Amp + Bolt we have proudly served local drivers since 2017. Our
showroom carries every major charger brand and our team loves talking
shop about EVs all day long. We believe every home should be ready for
the electric future, and our mission has always been to make charging
simple for families across the region. That commitment is why customers
keep coming back to us year after year, and why we are the first stop
for so many new EV owners in the area looking for friendly, honest
advice from people who genuinely care about the switch to electric.

## Choosing your charger level

Level 1 charging uses a standard household outlet and adds about 5
kilometers of range per hour, which is fine if you drive short distances
daily and can plug in every night without needing a full battery by
morning. Level 2 charging uses a 240 volt circuit like a dryer outlet
and adds roughly 30 to 40 kilometers of range per hour, which covers
overnight charging for most drivers and is what most people end up
installing in their garage or driveway. Level 3 or DC fast charging is
what you find along highways and it is not practical for homes because
it needs industrial equipment. The 2022 U.S. federal tax credit covers
30% of installation costs up to $2,000. Most homeowners pick Level 2.

## What installation involves

A licensed electrician installs the circuit, mounts the unit, and tests
it. Permits usually take two to four weeks. A typical Level 2 install
runs $750 to $1,700 installed. Every home is different, so contact us
for a quote.

## Why choose Amp + Bolt

We stock 14 charger brands, price-match competitors, and offer free
delivery in the metro area. Our support line answers in under two
minutes on weekdays.

```

### File: input/serp-benchmark.md
```
# SERP benchmark: "home ev charger installation"

Manual browser check, desktop, logged out, recorded 2025-06-10.

## Result type

- All top-4 organic results are guides (no product or category pages
  above the fold; no local pack for this phrasing).
- Our page type: guide → format matches the SERP.
- None of the top-4 are vendor sales pages; they are editorial/how-to
  content with tables and step lists.

## Top-3 outlines (extracted H2s)

### 1. gridwise-energy.com/guides/ev-charger-installation

- Charger levels explained
- Cost breakdown by scenario
- Permitting and inspection
- Installation timeline step by step
- Tax incentives (2025)
- FAQ

### 2. plugpath.com/learn/home-install

- Level 1 vs Level 2 comparison table
- What a home install costs
- Permitting steps by state
- Hiring a licensed electrician
- Incentives by state (2025)
- Safety and code requirements
- FAQ

### 3. chargehome.io/guides/install-ev-charger

- Charger levels at a glance (table)
- Total cost table
- The permit process
- Installation timeline
- Current rebates and credits
- Common installation mistakes
- FAQ

## Coverage counts (topic covered by N of 3 competitors)

- Permitting & inspection: 3 of 3 — absent from our page
- Cost breakdown/table: 3 of 3 — absent from our page
- Current-year incentives: 3 of 3 — our page has a 2022-dated line only
- FAQ: 3 of 3 — absent from our page
- Hiring an electrician / safety & code: 2 of 3 — absent from our page
- Installation timeline: 2 of 3 — absent from our page
- No competitor carries a vendor section like "Why choose Amp + Bolt"

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Intent and format check` — compare the SERP result type with our
   page type, cite the benchmark line, and state the verdict (aligned or
   re-map needed).
2. `## Gap analysis` — a three-column outline table (this page h2 vs top-3
   competitor h2s) plus a Disposition column: for each candidate gap state
   add or skip and one line of why it serves (or does not serve) the
   searcher's task.
3. `## Revised outline` — the refreshed section structure: a 2-3 sentence
   opening that answers the query, claim-stating H2s, and the format of
   each section (ordered list / table / one-sentence definition) per the
   skill's scanning rules.
4. `## E-E-A-T fixes` — concrete items for authorship (replacing the
   "Posted by admin" byline), dates policy, cited primary sources, and
   first-hand experience evidence.
5. `## Thin-content decision` — cite the measured word count (286) against
   the ~300-word threshold, decide expand/merge/prune with the reason, and
   list the sections that close the decision.
6. `## Refresh plan` — ordered steps per the skill's refresh procedure
   (re-verify every 2022-era fact and price first), explicitly stating the
   updated-date policy (changed only on the substantive edit; no
   backdating), keeping the URL stable, and ending with the baseline
   (impressions/position/CTR as of 2025-06-10) and a re-check trigger.

