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
  version: "1.1.0"
  author: website-agent-skills
  tags: featured-snippets, position-zero, snippet-formats, definition-sentences, comparison-tables, word-count-discipline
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
   format requires it — measure, never eyeball. A count outside the
   window is a defect to fix, not a near-miss to ship: under 40 words →
   add a concrete fact, unit, or scope/limitation sentence drawn from the
   cited source (never filler); over 60 → cut to the strongest
   self-contained core. Recount after editing; the delivered block must
   land inside the window. If the source facts cannot reach 40 words,
   the paragraph format does not fit that answer — choose another format
   or defer the query.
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

## Method provenance

40–60-word answer-first extraction-block method re-expressed from
AgriciDaniel/claude-seo answer/snippet guidance (`skills/seo-geo`,
`skills/seo-content-brief`, MIT, commit 5d7d85e); all wording original.
