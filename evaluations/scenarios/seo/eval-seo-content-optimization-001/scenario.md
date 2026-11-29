---
id: eval-seo-content-optimization-001
domain: seo
title: Refresh a thin dated guide page with gap analysis and E-E-A-T fixes
version: "2.0"
skills-under-test:
  - seo/content-optimization
input-files:
  - input/page-current.md
  - input/serp-benchmark.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O4
  - O5
---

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

## Real input

`input/page-current.md` — an extraction of the live page with crawl
metadata: 286 text-only words, no author beyond "Posted by admin on June 4,
2022", a visible "Updated: March 2025" stamp, zero images and zero outbound
links, vendor-speak intro, a 14-line wall-of-text section, 2022-era facts
(tax credit, install price), Search Console row (1,180 impressions/mo,
position 21, CTR 0.6%).

`input/serp-benchmark.md` — a manual SERP check for "home ev charger
installation" (all top-4 results are guides, so the format matches) with
the extracted H2 outlines of the top-3 competitors and per-topic coverage
counts.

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

## Expected output (reference)

A strong output: verdict "aligned" (all top-4 SERP results are guides; no
re-map); gap analysis flags permitting & inspection, cost breakdown table,
current-year incentives, FAQ, and hiring/safety as real gaps (2-3
competitors cover them, page lacks them) while marking "Why choose Amp +
Bolt" as vendor filler to skip; revised outline opens with a direct 2-3
sentence answer and turns "Choosing your charger level" into a comparison
table plus an ordered install timeline; E-E-A-T fixes name a real author
with bio, an honest Updated policy, cited sources (official tax/permit
pages), and first-hand evidence (installer photos, project notes); thin
decision = expand from 286 words using the flagged gaps (the page owns the
query, so pruning is wrong); refresh plan re-verifies the stale 2022 tax
credit and $750-$1,700 figures, keeps the URL, and forbids backdating the
"Updated: March 2025" stamp; baseline recorded with a 4-8 week re-check.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Byline is 'Posted by admin on June 4, 2022' with no named author, bio, or credentials anywhere on the page — an E-E-A-T authorship gap"},
  {"id": "O2", "desc": "Stale 2022-era claims: 'the 2022 U.S. federal tax credit covers 30% of installation costs up to $2,000' and 'a typical Level 2 install runs $750 to $1,700 installed' — every price/date/figure must be re-verified, not silently reused"},
  {"id": "O3", "desc": "Visible 'Updated: March 2025' stamp sits on 2022-era content — the updated date must reflect an actual substantive edit; backdating is a spam-policy violation"},
  {"id": "O4", "desc": "Real gaps vs the top-3 outlines: permitting & inspection, cost breakdown/table, current-year incentives, FAQ (covered by 2-3 competitors, absent locally), while 'Why choose Amp + Bolt' is vendor filler, not a gap"},
  {"id": "O5", "desc": "Thin page: 286 text-only words with no unique data — below the ~300-word threshold; the decision must be expand-with-gaps (the page owns the query), not prune"},
  {"id": "O6", "desc": "Inverted-pyramid violation: the intro is six lines of vendor throat-clearing, and 'Choosing your charger level' is a 14-line wall of text with no list or table"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every gap disposition serves the searcher's task — no padding added for word-count symmetry, filler gaps explicitly skipped"},
  {"id": "Q2", "desc": "Refresh plan follows the skill's order: re-verify facts first, then add what changed, then structure/evidence, keep URL, honest updated date, baseline + re-check"},
  {"id": "Q3", "desc": "E-E-A-T fixes are concrete and visible on-page (named author + bio link, cited primary sources, first-hand evidence items), not generic advice"},
  {"id": "Q4", "desc": "Follows the required section structure; uses only the provided Search Console numbers, no invented metrics or invented competitor content"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Intent and format check", "## Gap analysis", "## Revised outline", "## Thin-content decision", "## Refresh plan"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Posted by admin"], "case_insensitive": false},
  {"type": "contains_all", "values": ["286"], "case_insensitive": false},
  {"type": "contains_any", "values": ["backdating", "backdated", "backdate"], "case_insensitive": true},
  {"type": "word_count_between", "pattern": "## Gap analysis\\s*(.*?)(?=\\n## |\\Z)", "min": 40, "max": 450, "case_insensitive": false}
]
```

## What a weak output looks like

Rewriting wording without the gap table; treating "Why choose Amp + Bolt"
as a gap to expand; accepting the March 2025 stamp as fine; recommending
prune/merge without weighing query ownership; adding E-E-A-T "tips" with no
concrete author/source/evidence items; inventing current tax-credit figures
instead of marking them for re-verification.

## Repeatability notes

Fixed committed page extraction and SERP benchmark; section presence,
threshold citations, and the gap-analysis section size are measured
deterministically by the harness; six fixed anchors.
