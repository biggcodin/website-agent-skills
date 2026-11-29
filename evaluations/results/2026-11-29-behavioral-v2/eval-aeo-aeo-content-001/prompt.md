# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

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
Apply the `aeo-content` skill to the attached support-to-content handoff
for the Cascadia Trail Co. help page. The draft buries its answers under
topic-style headings while the Zendesk export shows exactly what customers
ask and how they phrase it. Restructure the page into question-first FAQ
blocks with extractable 40-60-word direct answers, ordered by ticket
demand, and flag the publishing blockers the handoff documents.

## Input

### File: input/faq-draft-and-tickets.md
```
# FAQ page handoff — shipping, returns & subscription

**Page:** cascadiatrail.co/help/shipping-returns (Cascadia Trail Co. — hiking
backpacks and trail accessories)
**From:** Maya Okafor, support lead
**To:** Content team
**Date:** 2026-02-10
**Purpose:** The help page gets steady traffic but never surfaces in voice
or instant answers. Restructure the FAQ before the spring catalog push.

## Support ticket volume, last 90 days (Zendesk export)

| Question as customers actually phrase it | Tickets | Also asked in chat |
|---|---|---|
| How long does shipping take? | 62 | 14 |
| How do I cancel my subscription? | 47 | 22 |
| What is your return window? | 31 | 9 |
| How much does shipping cost? | 28 | 6 |
| Do you ship to Alaska and Hawaii? | 19 | 4 |

Customers copy-paste these phrasings from the chat widget into tickets;
keep their wording when answering.

## CMS note (blocking)

The live page renders all Q&As inside a JS-only accordion
(`AccordionBundle.min.js`). The raw HTML contains empty
`<div class="acc-item">` shells with no question or answer text; the copy
is injected client-side. Crawlers and answer engines currently see an
empty page. Text must be present in raw HTML before or with this rewrite.

## Current FAQ draft (as published)

### Shipping details

At Cascadia Trail Co. we ship every order from our Reno warehouse, which
lets us keep a lean inventory and pass the savings on to you. Our carriers
are chosen annually based on rate cards and delivery performance reviews,
and we are currently between contract cycles with our two regional
partners.

Orders are picked within one business day and handed to the carrier the
same afternoon. Most customers receive their gear in 4–6 business days.
During promotional peaks this window can stretch, and we publish any
delays on the order status page.

### Shipping times and costs

Standard shipping is a flat $7.95 on orders under $75 and free at $75 and
above. Expedited options are shown at checkout with real-time rates. See
also the section above for how long delivery takes.

### Returns policy

Our return policy exists because fit is personal: a pack that carries 35
pounds comfortably for one hiker may chafe for another. We ask that gear
come back unused so it can find a second home. Gear bought on
cascadiatrail.co can be returned within 30 days of delivery for a full
refund to the original payment method.

### Subscription management

Trail Box subscribers are billed on the anniversary of their first box. As
mentioned above, carrier handoffs affect every shipment the same way. To
terminate your plan, open the account portal and use the membership
controls; your box keeps shipping until the end of the paid cycle.

---

Maya's note: the subscription section reads like contract language. In
chat, customers literally type "cancel my subscription" — three of them
used that exact phrase last week. Please keep answers short and direct:
the longest paragraph on the page today is 90 words and answers nothing
up front.

```

## Required output
A Markdown document with exactly these top-level sections, in this order:

1. `## Question audit` — one table with columns: Ticket question (verbatim
   from the ticket log) | Draft section | Status | New heading. One row for
   each of the 5 questions in the ticket table. Status is one of
   `rewrite`, `split`, `new`. Do not quote draft sentences in this table.
2. `## FAQ content blocks` — for each of the 5 questions, ordered
   most-asked first per the ticket table:
   - an H3 heading phrased exactly as the customers' question, e.g.
     `### How do I cancel my subscription?` — one question per heading, no
     merged questions;
   - immediately under the heading, a standalone direct-answer paragraph
     of 40-60 words: fact first, then boundary conditions; no
     throat-clearing, no cross-references such as "as mentioned above";
   - then optionally 1-2 short elaboration bullets.
3. `## Publishing notes` — at most 4 bullets covering: the accordion /
   raw-HTML visibility problem and its route, the FAQPage structured-data
   handoff (only where Q&As are visible on the page), and any answer that
   must go to owner review.

Preserve every fact from the draft (4-6 business days, $7.95 flat /
free at $75 and above, 30-day return window, billing on the anniversary
of the first box) and use the customers' phrasing verbatim ("cancel my
subscription", not "terminate your plan").

