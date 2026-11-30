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
   - Query fan-out variants: cover the 5–10 related phrasings an assistant
     derives from one head query as a cluster on the owning page [method
     adapted from coreyhaines31/marketingskills ai-seo, MIT].
   - Before content work, confirm priority pages are in each engine's
     underlying index (Bing Webmaster Tools for ChatGPT/Copilot, Brave
     submission for Claude) — an engine cannot cite what its index does
     not hold.
   Normalize each to a standalone question; dedupe near-variants.
2. **Map questions to pages**: one page owns a question family (all phrasings
   of one underlying question); answer once, completely, on the strongest
   page — do not scatter variants across shallow pages.
3. **Write question-first headings**: phrase the `<h2>`/`<h3>` as the
   question users type ("How long does shipping take?" not "Shipping
   details"). Keep natural language; no keyword fragments.
4. **Place a 40–60-word direct answer immediately under the heading**, then
   elaborate [the 40–60 band is a common heuristic from SERP-observed
   paragraph snippets — no study has measured an optimum; treat it as a
   target band, not a hard rule]:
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
