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
   the heading [best practice].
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

### SKILL: aeo/aeo-content
```markdown
---
name: aeo-content
description: >-
  Optimizes content for direct answers and answer engines: question-first
  headings, 40-60 word direct answers under each heading, FAQ page
  architecture, question mining from People-Also-Ask and support tickets,
  conversational phrasing, and answer placement rules. Use when building
  FAQ pages, restructuring articles for answer extraction, or when content
  fails to surface in instant answers and voice results.
license: MIT
metadata:
  domain: aeo
  version: "1.0.0"
  author: website-agent-skills
  tags: aeo, direct-answers, faq-page, question-mining, people-also-ask, answer-placement
  related: featured-snippets, aeo-structured-data, content-optimization, geo-content
---

# AEO Content (Direct Answers)

Structure pages so the answer to a question is extractable at a glance:
question-phrased headings, a 40–60-word direct answer immediately beneath,
then depth. Answer engines and voice assistants lift these blocks; classic
search uses them for snippets.

## When to use

- Building or restructuring an FAQ page or support content.
- An article answers the question but engines show competitors' answers.
- Mining new questions to add to existing content.

## When not to use

- Featured-snippet targeting for a specific keyword (format-matching
  method) → `featured-snippets`.
- FAQ/QAPage markup implementation → `aeo-structured-data`.
- Broad content quality/depth work → `content-optimization`.

## Prerequisites

- Target URLs and their question clusters (`keyword-research` output helps).
- `curl` for post-edit verification.
- Question sources available: SERP People-Also-Ask boxes, support tickets,
  site-search logs, reviews/comments.

## Procedure

1. **Mine the questions** — collect from, in value order:
   - Support tickets and chat transcripts (real pain, real words).
   - Site-search logs (zero-result searches included).
   - People-Also-Ask boxes for the topic's head queries (manual SERP check).
   - Comment threads, reviews, community/forum phrasing.
   Normalize each to a standalone question; dedupe near-variants.
2. **Map questions to pages**: one page owns a question family (all phrasings
   of one underlying question); answer once, completely, on the strongest
   page — do not scatter variants across shallow pages.
3. **Write question-first headings**: phrase the `<h2>`/`<h3>` as the
   question users type ("How long does shipping take?" not "Shipping
   details"). Keep natural language; no keyword fragments.
4. **Place a 40–60-word direct answer immediately under the heading**, then
   elaborate:
   ```html
   <h2>How long does standard shipping take?</h2>
   <p>Standard shipping takes 3–5 business days within the continental US,
      measured from order confirmation. Orders placed after 2 PM local time
      count from the next business day. Tracking activates once the carrier
      scans the parcel, usually within 24 hours of handoff.</p>
   <p><!-- depth: edge cases, international, holidays --></p>
   ```
   Rules: the answer stands alone (no "as mentioned above"); states the
   fact, then the boundary conditions; no throat-clearing intro.
5. **Match conversational phrasing**: use the words from the mined
   questions ("cancel my subscription" not "terminate your plan"); write
   numbers as both digits and words where ambiguity exists ("3 (three)
   business days" only if user data shows confusion — otherwise digits).
6. **Apply answer placement rules**:
   - Answer before elaboration, on every question block (inverted pyramid).
   - One question per heading; never merge two questions into one block.
   - Key answer in HTML text — not images, accordions that hide text from
     raw HTML, or JS-only panels.
7. **Build FAQ pages with architecture**: group by user task ("Ordering",
   "Shipping", "Returns"), 8–15 Q&As per group, most-asked first (from
   ticket volume), link each answer to the deep-dive page that owns the
   topic.
8. **Add matching structured data** via `aeo-structured-data` (FAQPage
   markup) — only where Q&As are visible on the page [confirmed policy].
9. **Verify the extraction path end-to-end**:
   ```bash
   curl -s <url> | grep -oE '<h[23][^>]*>[^<]*\?[^<]*' | head
   ```
   Every question heading found should be followed (in source order) by a
   `<p>` of 40–60 words.

## Decision guidance

| Situation | Action |
|---|---|
| Question needs a table/steps as its answer | Answer sentence + table/steps (`featured-snippets` formats) |
| Same question asked in 5 phrasings | One canonical block + variants in the FAQ list |
| Answer depends on jurisdiction/plan | State the default, list exceptions below it |
| Answer changes weekly | Generate from data; date-stamp; avoid hard-coding |
| No real questions found | Ask support team for top 10; do not invent demand |

## Verification

- `grep` shows question headings each followed by a 40–60-word paragraph in
  raw HTML.
- Reading any answer block alone fully answers its heading with no context.
- FAQ page: every entry visible in raw HTML (accordions render content, not
  lazy-loaded stubs).
- Spot-check in a search engine: query the exact question, confirm the page
  is a candidate surface over the following weeks.

## Failure handling

- No support-ticket access: proceed with PAA + site search only; mark
  ticket mining "skipped" in the report.
- Product answers are legal/compliance-sensitive: draft answers, flag for
  owner review before publishing — never ship unreviewed policy claims.
- CMS renders accordions as JS-only: route to `technical-seo` for
  rendering; content work waits until text is in raw HTML.

## Limitations

- Answer selection is automated and competitive; correct structure improves
  odds, never guarantees placement.
- PAA phrasing varies by region/language and over time — re-mine quarterly.
- Voice assistants add their own source preferences on top of page content.

## Completion criteria

- [ ] Question set mined from ≥ 2 real sources (tickets/logs/PAA)
- [ ] Each question family mapped to one owning page
- [ ] Question-first headings with 40–60-word standalone answers in HTML
- [ ] FAQ architecture grouped by task, most-asked first
- [ ] Structured data added via aeo-structured-data where applicable
- [ ] Post-edit curl verification passed; report per seo-standards.md

```

## Task
Reformat the provided Q&A content using the `featured-snippets` skill so
the answer is eligible for a search-engine featured snippet: a
definition-style direct answer paragraph of 40-60 words immediately
after the question, followed by a compact ordered list of steps, then
optional supporting details. Keep the technical content correct.

## Input

### File: input/snippet-question.md
```
# Question

How do I compress images for the web?

# Draft answer (current)

So a lot of people ask about image compression and honestly there are
many ways to go about it depending on your situation and what tools you
have available. Back in the day everyone just used JPEG for everything
but nowadays there are other options too. What matters is that your
pages should not be slow, and large images are often the reason a page
is slow, so you will want to do something about the file size before
you upload your images. Some people use plugins for this, others use
command line tools, and there are also online converters that can help
you with this task. In the end the exact approach depends on your
workflow, your CMS, and how much control you need over the output
quality, so just pick whatever seems reasonable for your project and
make sure the images are not too heavy for your visitors.

```

## Required output
A Markdown document with exactly:

1. `## Direct answer` — one paragraph of 40-60 words that answers the
   question completely on its own, starting with a definition-style
   sentence (e.g. "Image compression is the process of ...").
2. `## Steps` — an ordered list (1., 2., ...) of 5-7 concrete steps,
   each starting with a verb.
3. `## Details` — at most 3 short supporting bullets (tools, formats,
   common pitfalls).

