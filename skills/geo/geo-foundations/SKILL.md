---
name: geo-foundations
description: >-
  Explains and assesses generative-engine optimization (GEO): how AI answer
  engines retrieve, ground, and cite content, how citation differs from
  classic ranking, which factors raise citation likelihood, and a quick
  site GEO readiness check. Use when preparing a site for AI search
  visibility (ChatGPT, Perplexity, AI Overviews, Copilot), building a GEO
  strategy, or before running GEO content or monitoring work.
license: MIT
metadata:
  domain: geo
  version: "1.0.0"
  author: website-agent-skills
  tags: geo, generative-engine-optimization, ai-search, ai-crawlers, citations, ai-overviews
  related: geo-content, geo-technical, geo-monitoring, content-optimization
---

# GEO Foundations

Establish how generative engines (AI answer/search surfaces) select and cite
sources, assess whether a site is retrievable and citable, and set the
strategy frame. Content-level work continues in `geo-content`; crawler
access in `geo-technical`; measurement in `geo-monitoring`.

## When to use

- "We want to show up in ChatGPT/Perplexity/AI Overviews" — any entry point
  into GEO.
- Before starting content or technical GEO work on a site.
- Deciding where GEO effort ranks against classic SEO for this site.

## When not to use

- Editing content for citability → `geo-content`.
- AI crawler robots.txt/llms.txt/rendering decisions → `geo-technical`.
- Measuring current AI visibility → `geo-monitoring`.
- Classic ranking mechanics → `technical-seo`, `keyword-research`.

## Prerequisites

- `curl` for the readiness checks; the site's key topic list.
- Baseline honesty: no engine publishes its exact source-selection weights.

## Procedure

1. **Understand the pipeline** (mental model for all GEO work):
   - **Retrieve**: the engine's crawler or search layer fetches candidate
     documents (vendor crawler + search index, in parallel with classic
     ranking inputs).
   - **Ground**: the model selects passages that support the answer
     (passage-level, not page-level, selection).
   - **Synthesize + cite**: the answer is generated and a handful of source
     links attached. Being cited is a per-passage event — a page can rank
     #1 classically and never be cited, and vice versa.
2. **Know what differs from classic SEO**:

   | Dimension | Classic SEO | GEO |
   |---|---|---|
   | Unit of competition | Page/URL | Passage/claim |
   | Success state | Position 1–10 | Cited in the answer (no positions) |
   | Query style | Keywords | Full conversational questions |
   | Selection inputs | Documented ranking systems | Undocumented; research suggests passage quality/structure/corroboration matter |
   | Exclusion surface | robots.txt/meta robots | Same, plus vendor-specific AI crawlers |

3. **Assess the four GEO strategy pillars** — every fix maps to one:
   1. **Retrievable**: AI crawlers allowed, server-rendered content, clean
      sitemap (checks in `geo-technical`).
   2. **Extractable**: self-contained 40–60-word answer passages, clear
      claim-evidence structure (`geo-content`).
   3. **Attributable**: entity clarity (unambiguous brand/org identity,
      consistent descriptions), author credibility, schema support.
   4. **Corroborable**: claims match what other independent sources say;
      engines prefer statements consistent across the corpus [best-practice
      hypothesis from observed citation behavior, not documented weights].
      Operationalize it: inventory brand presence on YouTube, Reddit,
      Wikipedia, and LinkedIn with a manual search per platform and record
      the evidence (presence correlates with AI visibility; method framing
      adapted from zubair-trabzada/geo-seo-claude brand-mention analysis,
      MIT).
4. **Classify the business type first** — detection signals and per-type
   adjustments [method adapted from zubair-trabzada/geo-seo-claude
   geo-audit orchestrator, MIT]:

   | Type | Detection signals on the site | Extra emphasis |
   |---|---|---|
   | SaaS | Pricing page, signup CTAs, app. subdomain, integrations | Product/schema completeness, docs citability |
   | Local business | Address, maps embed, LocalBusiness schema, "near me" | NAP consistency, local entity signals |
   | E-commerce | Product listings, cart, Product schema, prices | Product schema + review/price freshness |
   | Publisher | Blog-heavy nav, article schema, author pages, RSS | Author entities, dates, citation-worthy stats |
   | Agency/services | Case studies, portfolio, team page | Service definitions, proof content |

5. **Index-membership prerequisite**: an engine cannot cite a page its
   search index does not hold — confirm priority pages are indexed by the
   engines' underlying indexes (Bing Webmaster Tools for ChatGPT/Copilot,
   Brave submission for Claude) before content work [method adapted from
   coreyhaines31/marketingskills ai-seo, MIT].
6. **Run the quick readiness check** (10 minutes, evidence for the report):
   ```bash
   curl -s https://example.com/robots.txt | grep -iE "gptbot|claudebot|perplexitybot|oai-searchbot"
   curl -s https://example.com/ | grep -c "<p"          # raw-HTML body text present?
   curl -s https://example.com/ | grep -io "application/ld+json" | head -1
   curl -s https://example.com/sitemap.xml | grep -c "<loc>"
   ```
   Score each: AI crawlers allowed (Y/N), body text in raw HTML (Y/N),
   structured data present (Y/N), sitemap healthy (Y/N), visible publish/
   updated dates (Y/N), entity definition block on homepage/about (Y/N),
   40–60-word quotable answers on key pages (Y/N), consistent org
   name/description across pages (Y/N).
7. **Rank the gaps**: access > extraction > attribution > corroboration —
   a blocked crawler makes everything else moot.
8. **Report** per [seo-standards.md](../../../standards/seo-standards.md)
   with the readiness checklist results and a pillar-level plan.

## Decision guidance

| Readiness result | Priority action |
|---|---|
| AI crawler blocked site-wide | Decide policy with owner, then `geo-technical` |
| Content JS-only | Server rendering becomes P0 |
| No quotable answer passages | `geo-content` rewrite of top pages |
| Entity identity inconsistent | Fix name/description/schema consistency first |
| All checks pass | Move to measurement (`geo-monitoring`) for baseline |

## Verification

- Every Y/N in the readiness check cites the fetched evidence line.
- The strategy plan names, for each pillar, the owning skill and the pages
  affected.
- No recommendation claims documented engine weights — the report labels
  retrieval/grounding factors as observed behavior and research findings.

## Failure handling

- robots.txt fetch fails: mark access status unknown; ask the user to
  confirm the host policy rather than guessing.
- Engines/tools unavailable for examples: proceed with static checks and
  note that citation-level assessment belongs to `geo-monitoring`.
- User expects guaranteed citations: state plainly that no method
  guarantees citations; effort raises the odds and is measurable over time.

## Limitations

- Engine internals are opaque and change frequently; this skill's factor
  model is a research-informed frame, not a spec.
- Citation behavior differs per engine (ChatGPT search, Perplexity, AI
  Overviews, Copilot) — findings from one engine don't transfer cleanly.
- No API-based visibility measurement here; that is `geo-monitoring`'s
  manual probe method.

## Completion criteria

- [ ] Pipeline and pillar model explained to the user in the report
- [ ] Readiness check executed with evidence for all 8 items
- [ ] Gaps ranked across the four pillars
- [ ] Each gap routed to geo-content / geo-technical / geo-monitoring
- [ ] Findings reported per the shared standard format
- [ ] Baseline readiness snapshot saved for later comparison
