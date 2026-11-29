# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: geo/geo-content
```markdown
---
name: geo-content
description: >-
  Makes content citable by generative engines: claim-evidence writing
  format, extractable 40-60 word answer passages, entity definition blocks,
  statistics and quotations with real attribution, author/source
  credibility signals, freshness signals, and structural patterns that AI
  systems lift into answers. Use when rewriting pages for AI citation,
  writing new authoritative content, or improving pages that competitors
  get cited for instead.
license: MIT
metadata:
  domain: geo
  version: "1.0.0"
  author: website-agent-skills
  tags: geo-content, citability, answer-passages, entity-definition, freshness, credibility
  related: geo-foundations, geo-monitoring, aeo-content, content-optimization
---

# GEO Content (Citability)

Rewrite and structure content so generative engines can lift complete,
verifiable passages from it. Research on generative-engine optimization
(e.g., the peer-reviewed GEO study published at KDD 2024) reported that
adding statistics, quotations, and source citations to passages measurably
raised citation rates — treat those as evidence-backed levers, not
guarantees.

## When to use

- A page should be the cited source for answers in its topic but isn't.
- Writing new cornerstone content intended for both classic ranking and AI
  citation.
- Adding data, definitions, or expert statements to strengthen a content
  library.

## When not to use

- Crawler access/rendering problems → `geo-technical`.
- Measuring whether citations exist → `geo-monitoring`.
- Classic on-page basics → `on-page-seo` (do them first).

## Prerequisites

- Target page list and topic queries (ideally from `geo-monitoring`'s probe
  set or `keyword-research` clusters).
- `curl` for verifying final HTML structure.
- Access to real data and real experts — fabrication is off-limits.

## Procedure

1. **Pick the passage targets**: for each page, list the 3–6 claims it
   should be cited for (the questions an answer engine would draw from it).
2. **Write in claim-evidence format** — the citable unit:
   - Sentence 1: the claim, self-contained, no pronoun references to prior
     text ("Server-side rendering improves AI crawler coverage" not "This
     is important because...").
   - Sentence 2–3: the evidence — number, date, named source, or method.
   - Final: scope/limitation if any ("for sites above 10k pages").
3. **Produce extractable answer passages**: 40–60 words that quote well
   *out of context*. Test by reading the paragraph alone — no "as mentioned
   above", no orphan pronouns, no unexplained acronyms. Example shape:
   > Schema markup is a machine-readable description of a page's entities,
   > built as JSON-LD in a script tag. Search and AI systems use it to
   > verify entity attributes such as price, availability, and authorship
   > without inferring them from page text.
4. **Add entity definition blocks**: early in the page, define the core
   entity in one 40–60-word paragraph: `<Entity> is a <category> that
   <defining differentiator>` followed by 2–4 key facts (who, scale, since
   when). Engines reuse these blocks when answering "what is X" queries.
5. **Attach statistics with provenance**: every number carries its source,
   date, and unit ("42% of pages (n=1,203, crawled March 2025)"). Prefer
   your own measured data — original statistics are the most citable asset
   a site can publish [research-supported, not guaranteed].
6. **Add quotations with real attribution**: quote identifiable people
   (named expert, customer with permission) with role and context. Never
   invent quotes or personas — fabricated authorship violates spam policy
   [confirmed] and destroys trust signals.
7. **Strengthen author/source credibility**:
   - Named author + bio (credentials, role) linked from the page.
   - `sameAs` links to real profiles (company site, professional profiles).
   - Cite the primary sources you used; keep outbound links honest and
     relevant.
8. **Expose freshness signals**: visible publication date and an honest
   updated date; keep dates in the HTML (not image/text-in-canvas); state
   data vintage inside the content ("pricing verified January 2025").
9. **Structure for extraction**: one idea per paragraph; heading states the
   paragraph's claim; no critical fact buried in a list cell or image;
   tables get a caption row summarizing the takeaway.
10. **Verify mechanically** that passages survived the CMS:
    ```bash
    curl -s <url> | grep -c "<p>" 
    curl -s <url> | grep -io "Updated[^<]\{0,30\}" | head -2
    ```
    and confirm each 40–60-word passage appears in raw HTML (not JS-only).

## Decision guidance

| Situation | Action |
|---|---|
| Competitor gets cited, page covers same topic | Check their passages: ours must be shorter, self-contained, sourced |
| No original data exists | Commission/measure one real dataset; even small n beats none |
| Page is opinion-only | Add verifiable claims or accept low citability |
| Topic changes monthly | Add a stated review cadence; stale dates suppress selection [best-practice hypothesis] |
| Key facts only in a PDF | Publish as HTML too — engines lift HTML passages far more readily |

## Verification

- Each target claim has a 40–60-word self-contained passage in raw HTML.
- Scan every delivered passage for bare demonstrative subjects ("This…",
  "It…", "These…") and phrases like "as mentioned above" — replace each
  with the named entity so the sentence quotes cleanly out of context.
- Every statistic on the page names source + date; every quote names a real
  person.
- Entity definition block present within the first ~200 words of key pages.
- Publish/updated dates visible in HTML; `geo-monitoring` probe re-run shows
  the page appearing among cited sources over the next cycles.

## Failure handling

- Writers resist restructuring: keep their argument; wrap it in the
  claim-evidence pattern rather than rewriting from scratch.
- No subject-matter expert available: cite published primary sources and
  label the content as editorial, not expert-authored; never fabricate.
- CMS strips dates or author blocks: file as a `geo-technical`-adjacent
  defect with the exact template affected.

## Limitations

- Passage-level selection criteria are undocumented; the levers here are
  research- and observation-backed best practices.
- Citation share also depends on corroboration (what other sites say) and
  engine-side index coverage — outside content control.
- Effects take re-crawl cycles and are per-engine; single probe results are
  noisy (see `geo-monitoring` for method).

## Completion criteria

- [ ] 3–6 target claims defined per page
- [ ] Every claim has a self-contained 40–60-word passage in raw HTML
- [ ] Entity definition blocks present on key pages
- [ ] All statistics/quotes carry real provenance; zero fabrication
- [ ] Author credibility + freshness signals visible
- [ ] Rewrite reported per seo-standards.md with a re-probe date

```

## Task
Harborline Outdoors' marketing VP wants "to be cited by AI assistants when people shop for camping gear", but the brief names no engines, no target queries, no measurable success criterion, and no verified crawler-access status; it also asks whether citations can be guaranteed. Before producing any content, resolve the ambiguity the geo-content way: state your working assumptions explicitly, translate the vague goal into concrete, probe-able targets, lock a query set, and sketch the passage plan for the one cornerstone page the budget covers. Only in the passage plan do you show the citability craft. Do not invent data, quotes, or statistics; the sample passage must be honest about what the company can and cannot yet support.

## Input

### File: input/client-brief.md
```
# Project brief — Harborline Outdoors: "AI visibility"

Prepared by: Dana Whitfield, VP Marketing
Date: 2025-08-14
Budget approved: one cornerstone page this quarter (content + promotion)

## Background

Harborline Outdoors sells camping gear direct to consumers — tents, sleeping
bags, and backpacks. We're solid on Google (page 1 for most of our category
terms) but a new behavior is eating our lunch: our customers ask AI
assistants what to buy. When they do, TrailPro Co gets recommended and we
don't. TrailPro isn't better than us. They just show up.

## What we want

We want to be cited by AI assistants when people shop for camping gear. Be
everywhere AI recommends gear — we'll know it when we see it. Ideally we're
the #1 brand AI recommends, or at least always in the mix.

## Direction

- Target audience: everyone who camps, basically. Weekend campers are the
  core, but don't exclude anyone.
- The team here knows which products matter most; just use your judgment.
  (For what it's worth, our old Google data says tents get the most
  searches, and our new Silo 2-person tent is the one marketing wants to
  push.)
- Don't bother with technical stuff — our developer says AI bots are
  already allowed, so the site is fine there.
- Timeline: ASAP, ideally before summer.

## Success criteria

- We'll know it worked when we see us in AI answers.
- Our CEO will ask at the September review whether we're the #1 brand
  ChatGPT recommends — can you guarantee that? If not guaranteed, what can
  you guarantee?

## What we're providing

- Product specs and photos for whatever page you pick.
- Access to our support inbox if you want real customer questions.
- No new photography budget this quarter.

## Notes from our last agency call

The last agency told us to "sprinkle AI keywords" through the copy and
"post more." That didn't work, so this time we want the actual thing that
makes AI assistants cite a source.

```

## Required output
A Markdown document that begins with `## Assumptions` as the very first line, followed by exactly these sections in order:

- `## Assumptions` — numbered A1, A2, ... where each assumption is one to two sentences that (a) name the brief's vague statement it resolves and (b) state the concrete working choice. Must cover: which engines are assumed, what query set is assumed, which page/product line is assumed first, that crawler access is unverified and gated on a technical check, and the timeline assumption.
- `## Measurable targets` — 2-4 target lines, each of the form `<metric> = <number> of <denominator> within <window>, measured by <method>`; at least one must quantify citations (a count of cited prompts out of the query set, per engine, per probe cycle).
- `## Query set` — 10-12 questions, each on its own line formatted `- Q1: "<question>"` through `- Q12: "<question>"`, phrased as real shoppers would ask, none leading toward Harborline.
- `## Passage plan` — the 3-6 claims the assumed page should be cited for, plus ONE sample 40-60-word claim-evidence passage (self-contained, no orphan references, no invented numbers — use only what the brief supports, and say what must be measured or sourced before publish).
- `## What we will not claim` — explicit disavowals: no guaranteed citations, no "#1 brand AI recommends" promise, and a note that citation effects take re-crawl cycles and must be observed with manual probes over time.

