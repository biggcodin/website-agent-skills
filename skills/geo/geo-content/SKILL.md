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
  version: "1.1.0"
  author: website-agent-skills
  tags: geo-content, citability, answer-passages, entity-definition, freshness, credibility, completeness-sweep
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
11. **Run the completeness sweep** (mandatory when auditing an existing
    draft; writing rules alone do not guarantee detection). Re-read the
    draft sentence by sentence and emit a numbered defect list tied to
    the exact wording for each violation class:
    - Orphan references: every "This…", "It…", "These…", "As mentioned
      above…" sentence that cannot be quoted out of context.
    - Statistics without provenance: every number missing metric + unit +
      source + date (+ sample basis where applicable) — including every
      table figure: tables need a caption row stating the takeaway and
      the basis of the figures.
    - Unattributed quotes: any quotation naming no person or role.
    - Unexplained acronyms: every acronym appearing in a candidate
      passage (WMS, SKU, 3PL, …) must be defined at first use.
    - Missing freshness signals: no publish/updated dates anywhere.
    Fix all findings, then re-run the sweep until it is empty.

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
- Deterministic score: run `python3 scripts/citability_scorer.py --file
  <rendered.html>` (or the URL form) before and after the rewrite; report
  both page scores and the weakest-5 blocks, and require the after score
  to improve with no unproven statistic left in the bottom blocks
  (method adapted from zubair-trabzada/geo-seo-claude, MIT).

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
