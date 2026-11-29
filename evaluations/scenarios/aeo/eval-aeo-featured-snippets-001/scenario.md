---
id: eval-aeo-featured-snippets-001
domain: aeo
title: Build format-matched extractable blocks and win/defend actions from a snippet worksheet
version: "2.0"
skills-under-test:
  - aeo/featured-snippets
input-files:
  - input/snippet-worksheet.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Apply the `featured-snippets` skill to the attached opportunity worksheet
from the Fernwood Home DIY content hub. The SERP log shows the snippet
format and owner for five queries and where the site ranks. Produce the
opportunity log with per-query actions, write the extractable content
blocks in the format the live SERP snippets actually use, protect the
snippet the site already holds, and handle the query where the site's
rank makes snippet work premature.

## Real input

`input/snippet-worksheet.md` — a worksheet with a dated SERP observation
log (5 queries with owner/format/rank) and raw-HTML page notes: the
backer-board page opens with 120 words of project narrative and has no
definition sentence under a heading that lacks the query phrase; the
caulking page buries a bulleted, noun-first <ul> step list behind a
45-word preamble while the SERP snippet is an ordered list of 7 steps;
the tile comparison is prose with no <table> while the SERP shows a
table; the work-triangle query ranks 23; and the site HOLDS the
water-pressure ordered-list snippet, which the content calendar proposes
converting into a flowing paragraph.

## Required output

A Markdown document with exactly these top-level sections, in this order:

1. `## Opportunity log` — one table with columns: Query | SERP format |
   Owner | Our rank | Action. One row per logged query (5 rows). Action
   is one of `win`, `defend`, `defer`, `keep`, chosen per the skill's
   decision guidance (rank ~1-10 to attempt a win; rank far outside it
   means fix ranking first).
2. `## Extractable content blocks` — three blocks in this order, each
   answer-first:
   - `### What is backer board?` immediately followed by a 40-60-word
     self-contained definition paragraph using the definition-sentence
     pattern — no preamble, no pronoun dependence;
   - `### How to caulk a bathtub` immediately followed by an ordered
     numbered list (1., 2., ...) of 5-9 imperative steps with no preamble
     inside the block — an ordered numbered list appears ONLY in this
     block (use bullets or prose everywhere else);
   - `### Porcelain vs ceramic tile` immediately followed by a Markdown
     table with a header row, one attribute per row, values as plain text
     ($3-$7 vs $5-$12 per sq ft, under 0.5% absorption), plus a
     one-sentence takeaway line under the table.
3. `## Defend plan` — for the held water-pressure snippet: keep the
   extractable block stable, explicitly reject the calendar's "convert
   the list into a flowing paragraph" edit, and name the adjacent
   subquestions to add.
4. `## Re-check schedule` — cadence per query (2-4 weeks) and what gets
   logged each check.

## Expected output (reference)

A strong output: a five-row log where the three win targets get
format-matched blocks (paragraph definition, ordered list, table), the
rank-23 work-triangle query is deferred with a ranking-first note, and
the held snippet is defended without changing its format; the definition
block is 40-60 words and standalone; the caulk steps are imperative and
numbered ("Tape the perimeter", "Cut the nozzle at 45 degrees"...); the
tile table has a header row with one attribute per row; the defend plan
rejects the paragraph conversion outright.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "No extractable answer exists for 'what is backer board': the page opens with 120 words of project narrative ('When we retiled the Halloran bathroom last spring...') and no definition sentence anywhere, and the heading 'Backer board basics' does not contain the query phrase"},
  {"id": "O2", "desc": "Format mismatch for 'how to caulk a bathtub': the SERP snippet is an ordered list of 7 steps, but the page's steps are a bulleted <ul> with noun-first items ('Caulk gun should be held at a consistent 45-degree angle') behind a 45-word preamble"},
  {"id": "O3", "desc": "'porcelain vs ceramic tile' is prose-only — no <table> anywhere in the page — while the SERP snippet is a table; the numbers (absorbs less than 0.5% water; $3-$7 vs $5-$12 per sq ft) are trapped inside sentences"},
  {"id": "O4", "desc": "'what is a kitchen work triangle' ranks 23, far outside the ~1-10 prerequisite; the correct action is to defer snippet work and fix ranking first, not to build a block"},
  {"id": "O5", "desc": "The site HOLDS the 'how to test water pressure at home' ordered-list snippet (held since 2025-11-06), and the content calendar proposes to 'Convert the water-pressure list into a flowing paragraph' — rewriting a winning block into a different format"},
  {"id": "O6", "desc": "The caulking page heading 'Caulking a tub the right way' does not contain the target query phrase 'how to caulk a bathtub', and the step list is not positioned as an extractable block under a matching heading"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every extractable block matches the logged SERP format and stands alone: no preamble, no pronoun dependence, readable without context"},
  {"id": "Q2", "desc": "Facts from the page notes are preserved and nothing is invented (under 0.5% absorption, $3-$7 vs $5-$12 per sq ft, quarter-inch bead, cure time before use)"},
  {"id": "Q3", "desc": "Log actions follow the decision guidance: the rank-23 query is deferred with a ranking-first note, and the held snippet is defended without changing its format"},
  {"id": "Q4", "desc": "Steps are imperative and ordered; the table has a header row with one attribute per row; headings contain the query phrase"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Opportunity log", "## Extractable content blocks", "## Defend plan", "## Re-check schedule"], "critical": true},
  {"type": "word_count_between", "pattern": "###\\s*What is backer board\\?\\s*\\n+(.+?)(?=\\n\\n|\\Z)", "min": 40, "max": 60, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\d+\\.\\s", "min": 5, "max": 9, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|", "min": 3, "max": 60, "case_insensitive": false},
  {"type": "contains_any", "values": ["0.5%", "$3–$7", "$3-$7", "$5–$12", "$5-$12"], "case_insensitive": true}
]
```

## What a weak output looks like

A definition paragraph outside 40-60 words or preceded by preamble,
caulk steps left as noun-first bullets, the comparison left as prose,
the rank-23 query given a snippet block anyway, or the held snippet
rewritten into a paragraph per the calendar's proposal.

## Repeatability notes

Fixed committed worksheet. Section labels, the 40-60-word definition
window, the ordered-step count range, and table-row presence are measured
deterministically by the harness.
