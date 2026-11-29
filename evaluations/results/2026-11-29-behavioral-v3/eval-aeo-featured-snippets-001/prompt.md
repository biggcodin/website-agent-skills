# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: aeo/featured-snippets
```markdown
---
name: featured-snippets
description: >-
  Wins and defends featured snippets: identifying snippet opportunities,
  matching the existing snippet format (paragraph, list, table, video),
  structuring content for extraction (definition sentences, ordered steps,
  comparison tables), and win/defend procedures. Use when a keyword shows a
  featured snippet, when a competitor owns a snippet we want, or when
  protecting snippets we already hold.
license: MIT
metadata:
  domain: aeo
  version: "1.0.0"
  author: website-agent-skills
  tags: featured-snippets, position-zero, snippet-formats, definition-sentences, comparison-tables
  related: aeo-content, aeo-structured-data, on-page-seo
---

# Featured Snippets (Position Zero)

Target, win, and defend featured snippets by matching the SERP's existing
snippet format and putting an extractable answer where the engine expects
it. Snippet selection is automated: this method raises the odds; it cannot
guarantee placement [best practice, not confirmed behavior].

## When to use

- A target query displays a featured snippet and the site ranks top-10.
- A competitor holds a snippet on a commercially important query.
- Auditing which snippets the site already holds and how to keep them.

## When not to use

- FAQ/support answer architecture → `aeo-content`.
- Structured data for eligibility → `aeo-structured-data`.
- Queries with no snippet in the SERP → treat as normal `on-page-seo` work.

## Prerequisites

- Manual SERP inspection (browser) or user-provided rank/SERP data for the
  target queries. No bulk SERP scraping.
- `curl` for verifying final HTML structure.

## Procedure

1. **Identify opportunities**: for each target query where the site ranks
   ~positions 1–10, check the live SERP for a snippet. Log: query, snippet
   owner, snippet format, current snippet source block. Prioritize by
   commercial value — snippet CTR is shared with position 1, so win only
   where the click or brand exposure matters.
2. **Match the format** — engines overwhelmingly draw the replacement from
   content shaped like the current snippet [best practice]:

   | Snippet type | Trigger queries | Content shape to provide |
   |---|---|---|
   | Paragraph | what is / why / can / definition | 40–60 word definition or direct answer |
   | List (ordered) | how to / steps | numbered steps, 5–9 items, imperative verbs |
   | List (unordered) | best / types / benefits | short scannable items with consistent naming |
   | Table | comparison / specs / pricing | `<table>` with proper header row, one attribute per row |
   | Video | tutorial / visual how-to | clear step chapters, descriptive titles |

3. **Structure content for extraction**:
   - **Definition sentence pattern** (for paragraph snippets): "`<Term>` is
     a `<category>` that `<defining differentiator>`." placed directly under
     the question-phrased heading, 40–60 words, self-contained.
   - **Ordered steps**: `<h2>How to <task></h2>`, then either an `<ol>` with
     imperative first words ("Measure the opening", "Cut the rail") or
     `h3`-per-step with the step sentence first. No preamble inside the
     extractable block.
   - **Tables for comparisons**: real `<table>` markup (not divs/images),
     `<th>` header row, one attribute per row, values as plain text — plus
     a one-sentence takeaway caption above or below.
4. **Position the block**: answer block immediately after the matching
   heading and before narrative depth; the target query phrase appears in
   the heading [best practice]. When the page's existing heading lacks the
   query phrase, log the heading fix as part of the block's action.
5. **Publish and wait**: snippets update on re-crawl + re-selection cycles
   (days to weeks). Record the publish date; do not churn the block weekly.
6. **Win procedure** (competitor holds it): match format → put a tighter,
   more complete answer earlier → close any subquestion gaps their block
   leaves open → re-check SERP in 2–4 weeks.
7. **Defend procedure** (we hold it): expand coverage of adjacent
   subquestions on the same page, keep the extractable block stable, and
   add supporting data (table rows, steps) competitors would need to
   out-build. Avoid rewriting a winning block into a different format.
8. **Log outcomes** per query: date, held/won/lost, format, evidence
   screenshot or SERP note — feed monthly review per the shared standard.
9. **Self-check extractable blocks** before delivery: count the words of
   each paragraph block against the 40–60 window, count the steps against
   the 5–9 range, and confirm an ordered list appears only where the
   format requires it — measure, never eyeball.
10. **Misinformation hygiene**: when auditing or flagging a false claim,
    quote it verbatim exactly once; everywhere else refer to it
    indirectly ("the draft's wait time") — never repeat the wrong figure
    as a bare fact.

## Decision guidance

| Situation | Action |
|---|---|
| Snippet format is a table, our page has prose | Build the `<table>` version |
| Site ranks 15+ for a snippet query | Fix ranking first (`content-optimization`); snippet follows rank |
| Snippet answers need frequent updates | Keep block data-driven and date-stamped |
| Query is a brand comparison | Table with neutral criteria; no disparagement claims |
| We hold two formats on one query (dup) | Consolidate to the higher-CTR format block |
| Snippet CTR cannibalizes position-1 CTR | Accept if strategic; measure via Search Console data |

## Verification

- `curl -s <url> | grep -A3 '<h2>How to <task></h2>' | grep -c '<ol>'` —
  extraction block is in raw HTML directly under the heading (adapt per
  format).
- Paragraph block: 40–60 words, no pronoun dependence, readable standalone.
- Tables: `grep -c '<th'` ≥ 1 (header row present); no tables rendered from
  images.
- SERP re-check log shows the target query's snippet state per date.

## Failure handling

- SERP access blocked: work from the user's SERP exports; mark format
  detection "user-reported".
- Page can't outrank snippet owner: stop snippet work, hand back to
  `content-optimization` with the evidence.
- Snippet lost after edits: restore prior block structure from the log,
  change one variable at a time.

## Limitations

- Selection is automated and multi-signal (rank still matters most);
  formatting alone rarely wins from position 6+.
- Engines test formats dynamically: a held snippet can change format
  without any edit on your side.
- Snippet presence/absence is volatile day-to-day; log trends, not single
  observations.

## Completion criteria

- [ ] Opportunity list built with formats and owners logged
- [ ] Content blocks match SERP format; extraction blocks verified in HTML
- [ ] Win/defend procedures executed with dated SERP evidence
- [ ] Outcome log updated (held/won/lost per query)
- [ ] CTR impact noted where user data exists
- [ ] Report per seo-standards.md with re-check dates

```

## Task
Apply the `featured-snippets` skill to the attached opportunity worksheet
from the Fernwood Home DIY content hub. The SERP log shows the snippet
format and owner for five queries and where the site ranks. Produce the
opportunity log with per-query actions, write the extractable content
blocks in the format the live SERP snippets actually use, protect the
snippet the site already holds, and handle the query where the site's
rank makes snippet work premature.

## Input

### File: input/snippet-worksheet.md
```
# Featured-snippet worksheet — Fernwood Home (DIY content hub)

Prepared: 2026-02-02 · Analyst: R. Vance · Cluster: tiling & plumbing
Sources: manual SERP checks (desktop, logged below) + Search Console
export 2026-01-31. All page notes were taken from raw HTML inspection.

## SERP observation log

| Date checked | Query | Snippet owner | Snippet format | Our rank |
|---|---|---|---|---|
| 2026-01-28 | how to caulk a bathtub | HomeRepair Digest | ordered list, 7 steps | 4 |
| 2026-01-28 | what is backer board | TileDepot Guide | paragraph, 48 words | 6 |
| 2026-01-29 | porcelain vs ceramic tile | FloorCover Weekly | table, 6 rows | 5 |
| 2026-01-29 | what is a kitchen work triangle | (none shown) | (no snippet) | 23 |
| 2026-01-30 | how to test water pressure at home | fernwoodhome.com (US) | ordered list, 6 steps | 1 |

## Page notes (current state)

### fernwoodhome.com/tiling/backer-board — target query: "what is backer board"

Current heading: "Backer board basics".
The page opens with 120 words of project narrative ("When we retiled the
Halloran bathroom last spring, we learned the hard way what goes behind
tile…") before the term backer board is first explained — and even then
only inside a materials list ("you will need cement backer board on
studs"). No definition sentence exists anywhere on the page.

### fernwoodhome.com/plumbing/caulk-a-bathtub — target query: "how to caulk a bathtub"

Current heading: "Caulking a tub the right way".
A 45-word preamble ("Before you start, gather your supplies and plan on a
free afternoon; a rushed bead is a redo…") precedes the step list, which
is a bulleted <ul>, not a numbered list:

- Caulk gun should be held at a consistent 45-degree angle
- Bead size of about a quarter inch works for most tub surrounds
- Silicone caulk is what tubs need, not acrylic
- Painter's tape lines are applied by most DIYers before the bead
- The bead is smoothed before a skin forms
- Cure time is what you must respect before using the tub

No step numbers in the HTML; no <ol> tag anywhere on the page.

### fernwoodhome.com/tile/porcelain-vs-ceramic — target query: "porcelain vs ceramic tile"

The comparison is two prose paragraphs. There is no <table> anywhere in
the page; every number lives inside a sentence: porcelain fires hotter
and absorbs less than 0.5% water; ceramic runs $3–$7 per sq ft installed
versus porcelain $5–$12; ceramic suits walls and light-duty floors while
porcelain handles heavy traffic and freeze-thaw cycles.

### fernwoodhome.com/design/kitchen-work-triangle — target query: "what is a kitchen work triangle"

Ranks 23. Article exists but is thin (420 words, no structure).

### fernwoodhome.com/plumbing/test-water-pressure — WE HOLD the snippet

Held since 2025-11-06. Extractable block: <h2>How to test water pressure
at home</h2> directly followed by an <ol> of 6 imperative steps. Block
unchanged since publish; SERP state confirmed 2026-01-30.

## Content calendar proposal (queued for next sprint)

"Convert the water-pressure list into a flowing paragraph and merge it
with the regulator explainer — diversifies the page."

```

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

