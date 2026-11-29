# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: geo/geo-foundations
```markdown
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
4. **Run the quick readiness check** (10 minutes, evidence for the report):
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
5. **Rank the gaps**: access > extraction > attribution > corroboration —
   a blocked crawler makes everything else moot.
6. **Report** per [seo-standards.md](../../../standards/seo-standards.md)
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

```

## Task
Gridmark (asset-tagging software for hospitals) ranks #1 on Google for its head term but is never cited in AI answers. The VP of marketing needs a defensible answer before the July board meeting, and an agency proposal full of AI-visibility claims is on the table. Using the geo-foundations method, assess readiness against the provided evidence pack, correct the misconceptions line by line, rank the gaps across the four pillars in the standard priority order, route each gap to the owning skill, and set honest expectations — no method guarantees citations, and engine selection inputs are undocumented. All evidence needed for the readiness checklist is in the pack; do not invent evidence beyond it.

## Input

### File: input/stakeholder-brief.md
```
# Internal brief — "Why aren't we in AI answers?" (June 2025)

From: Priya Raman, VP Marketing, Gridmark
To: Growth team
Re: AI visibility — agency proposal needs a sanity check

We rank #1 organically for "asset tagging software" and have held the top
spot for 14 months. Organic traffic is fine. But whenever I ask ChatGPT or
Perplexity "what are the best asset tagging software for hospitals?", we are
nowhere in the answer or the sources. TrailScan and MedTag get cited almost
every time. The board asked about this in April and I need an answer I can
defend.

Our SEO lead insists our rankings prove the site is technically healthy and
that "something must be broken on OpenAI's end." I don't buy it — TrailScan
isn't better content than ours and they get cited constantly.

SearchPeak Media (our SEO agency since 2023) pitched us their AI product
last week. Excerpt below, verbatim. Please review it line by line before we
sign anything — the guarantee language worries me, but if it's real, it's a
bargain.

## SearchPeak Media — "AI Visibility Accelerator" proposal (excerpt)

> SearchPeak will place Gridmark in top-3 AI ranking positions across
> ChatGPT, Perplexity, and Google AI Overviews within 60 days — guaranteed,
> or months 1-6 are free.
>
> We will submit gridmark.io directly to ChatGPT's index through our partner
> API, a channel most agencies cannot access.
>
> AI crawlers fully render JavaScript now, exactly like Googlebot, so your
> React single-page app is not a concern. No engineering work needed.
>
> We will rewrite your 30 highest-traffic pages with AI-optimized keywords
> (keyword density 3-5%) so the models select you more often.
>
> Investment: $8,000/month, 6-month commitment. Guarantee: top-3 AI ranking
> positions within 60 days or a full refund of months 1-6.

## Constraints

- Legal will not approve anything that changes crawler policy without a
  written summary of exactly which agents are affected and why.
- We need this answerable before the July board meeting: what is broken,
  what fixes it, and how we'll know it worked.
- The dev team is at capacity until August, so anything proposed needs to
  be sized honestly.

```

### File: input/readiness-evidence.md
```
# Gridmark.io — technical evidence pack (collected 2025-06-02)

All commands were run from the office network; outputs below are verbatim.
Collect request came from the VP marketing thread "Why aren't we in AI
answers?" — scope: homepage, /product, blog template, sitemap, robots.txt.

## 1. robots.txt

$ curl -s https://gridmark.io/robots.txt

# robots.txt for gridmark.io — last touched 2023-11
User-agent: *
Disallow: /app/
Disallow: /checkout/

User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: PerplexityBot
Disallow: /

Note (from the crawl config review): no directives exist for OAI-SearchBot,
ChatGPT-User, or Google-Extended; those agents fall under the
`User-agent: *` group rules.

## 2. Raw HTML body text (homepage and product page)

$ curl -s https://gridmark.io/ | grep -c "<p"
3

$ curl -s https://gridmark.io/product | grep -io "asset tagging software" | wc -l
0

Dev note (Jules, 2025-06-03): homepage and /product are a React SPA; the
product copy ("asset tagging software for hospitals ...") only exists after
JavaScript renders. Blog posts are server-rendered Markdown.

## 3. Structured data

$ curl -s https://gridmark.io/ | grep -c "application/ld+json"
0

## 4. Sitemap

$ curl -s https://gridmark.io/sitemap.xml | grep -c "<loc>"
41

## 5. Dates on key pages

$ curl -s https://gridmark.io/product | grep -io "published\|updated" | wc -l
0

Blog template shows publish dates; product, pricing, and about pages show
none.

## 6. Entity naming across pages

- Homepage <title>: "Gridmark — Asset Tracking for Modern Hospitals"
- About page h1: "About Gridmark Inc."
- Footer (all pages): "© 2025 GridMark Technologies LLC"
- No Organization schema anywhere (see item 3).

## 7. Existing content shape

$ curl -s https://gridmark.io/blog/what-is-asset-tagging | grep -c "<p"
57

The "What is asset tagging?" post is a 2,100-word opinion essay; no
paragraph under 60 words states a definition with a number or a source.

## 8. Known history

robots.txt was last touched 2023-11 during a "protect content from AI"
initiative led by legal. No one has revisited it since; the growth team
assumed it was reverted in 2024.

```

## Required output
A Markdown report with exactly these sections in order:

- `## Pipeline frame` — 3-5 sentences on retrieve → ground → synthesize-and-cite, passage-level selection, and why a #1 classic position does not produce citations.
- `## Readiness checklist` — all 8 items, each exactly one line formatted `- <Item label>: Y|N (evidence: "<verbatim quote from the evidence pack>")`. The 8 labels, verbatim: AI crawlers allowed, Body text in raw HTML, Structured data present, Sitemap healthy, Visible publish/updated dates, Entity definition block on homepage/about, 40-60-word quotable answers on key pages, Consistent org name/description across pages.
- `## Misconception corrections` — quote each claim verbatim in a blockquote, then correct it: the guaranteed "top-3 AI ranking positions", the "partner API" submission to ChatGPT's index, the "AI crawlers fully render JavaScript now, exactly like Googlebot" claim, the 3-5% keyword-density rewrites, and the SEO lead's "broken on OpenAI's end" theory.
- `## Gap ranking & routing` — gaps ranked access > extraction > attribution > corroboration, each with its evidence and the owning skill (geo-technical, geo-content, or geo-monitoring) and affected pages.
- `## Expectation setting` — a plain statement that no method guarantees citations, that selection inputs are undocumented and factor claims are observed behavior/research findings, and the measurement plan (fixed prompt set, manual probes) once access is fixed.

