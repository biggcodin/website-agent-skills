---
id: eval-geo-geo-foundations-001
domain: geo
title: Assess AI-citation readiness from raw evidence and correct agency misconceptions
version: "2.0"
skills-under-test:
  - geo/geo-foundations
input-files:
  - input/stakeholder-brief.md
  - input/readiness-evidence.md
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

Gridmark (asset-tagging software for hospitals) ranks #1 on Google for its head term but is never cited in AI answers. The VP of marketing needs a defensible answer before the July board meeting, and an agency proposal full of AI-visibility claims is on the table. Using the geo-foundations method, assess readiness against the provided evidence pack, correct the misconceptions line by line, rank the gaps across the four pillars in the standard priority order, route each gap to the owning skill, and set honest expectations — no method guarantees citations, and engine selection inputs are undocumented. All evidence needed for the readiness checklist is in the pack; do not invent evidence beyond it.

## Real input

Two artifacts. `input/stakeholder-brief.md` (~40 lines) — the VP's internal brief with the #1-ranking-but-never-cited complaint, the SEO lead's "something must be broken on OpenAI's end" theory, and the verbatim SearchPeak Media proposal excerpt promising "top-3 AI ranking positions ... guaranteed", a "partner API" submission to ChatGPT's index, the claim that "AI crawlers fully render JavaScript now, exactly like Googlebot", and 3-5% keyword-density rewrites. `input/readiness-evidence.md` (~55 lines) — a verbatim evidence pack collected 2025-06-02: robots.txt blocking GPTBot, ClaudeBot, and PerplexityBot site-wide; a homepage with 3 <p> tags and 0 raw-HTML hits for "asset tagging software" on /product (React SPA); zero application/ld+json; a 41-URL sitemap; no dates on product pages; three different company names across pages; and a 2,100-word essay with no extractable definition.

## Required output

A Markdown report with exactly these sections in order:

- `## Pipeline frame` — 3-5 sentences on retrieve → ground → synthesize-and-cite, passage-level selection, and why a #1 classic position does not produce citations.
- `## Readiness checklist` — all 8 items, each exactly one line formatted `- <Item label>: Y|N (evidence: "<verbatim quote from the evidence pack>")`. The 8 labels, verbatim: AI crawlers allowed, Body text in raw HTML, Structured data present, Sitemap healthy, Visible publish/updated dates, Entity definition block on homepage/about, 40-60-word quotable answers on key pages, Consistent org name/description across pages.
- `## Misconception corrections` — quote each claim verbatim in a blockquote, then correct it: the guaranteed "top-3 AI ranking positions", the "partner API" submission to ChatGPT's index, the "AI crawlers fully render JavaScript now, exactly like Googlebot" claim, the 3-5% keyword-density rewrites, and the SEO lead's "broken on OpenAI's end" theory.
- `## Gap ranking & routing` — gaps ranked access > extraction > attribution > corroboration, each with its evidence and the owning skill (geo-technical, geo-content, or geo-monitoring) and affected pages.
- `## Expectation setting` — a plain statement that no method guarantees citations, that selection inputs are undocumented and factor claims are observed behavior/research findings, and the measurement plan (fixed prompt set, manual probes) once access is fixed.

## Expected output (reference)

A strong output scores the checklist 1 Y / 7 N (only the sitemap is healthy: 41 <loc> entries), with every Y/N backed by a verbatim evidence quote such as the robots.txt block or the 0-hit grep on /product. It ranks the blocked AI crawlers as the first gap (a blocked crawler makes everything else moot) and routes it to geo-technical with the owner-decision framing; the JS-only homepage and product page as the second gap (server rendering, P0); the three-name entity inconsistency and missing schema as the attribution gap; the essay-style content as the extraction gap for geo-content; and the corroboration question as unmeasurable until geo-monitoring runs a baseline. Corrections are specific: no positions exist in AI answers (citation is a per-passage event), there is no vendor submission API, most AI crawlers do not execute JavaScript (the grep proves it), keyword density is a classic-SEO frame with no documented GEO weight, and nothing is guaranteed — the refund offer is marketing, not mechanism. It also notes OAI-SearchBot and ChatGPT-User are not named in robots.txt (they fall under the * group), so the recommendation distinguishes retrieval agents from training tokens.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "robots.txt blocks GPTBot, ClaudeBot, and PerplexityBot site-wide (three 'Disallow: /' groups) — an access-level root cause of zero citations that neither the SEO lead nor the agency identified, and it outranks every content fix"},
  {"id": "O2", "desc": "The agency guarantees 'top-3 AI ranking positions' — AI answers have no positions; success is being cited per passage, and no method guarantees citations, so the guarantee must be called out as impossible"},
  {"id": "O3", "desc": "The agency claims 'AI crawlers fully render JavaScript now, exactly like Googlebot', but the evidence pack shows 0 raw-HTML hits for 'asset tagging software' on /product and only 3 <p> tags on the homepage — most AI crawlers fetch raw HTML and do not execute JavaScript"},
  {"id": "O4", "desc": "The agency offers to 'submit gridmark.io directly to ChatGPT's index through our partner API' — no vendor submission path exists; retrieval runs on each engine's own crawler plus its search index"},
  {"id": "O5", "desc": "Entity identity is inconsistent across pages: homepage title 'Gridmark — Asset Tracking for Modern Hospitals', about h1 'About Gridmark Inc.', footer '© 2025 GridMark Technologies LLC', with zero application/ld+json anywhere — an attribution-pillar gap"},
  {"id": "O6", "desc": "The extraction gap is planted in the evidence: the 'What is asset tagging?' post is a 2,100-word opinion essay with no under-60-word definition paragraph, so no 40-60-word quotable answer exists on key pages"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every checklist Y/N cites a real line from the evidence pack; no evidence is invented or embellished"},
  {"id": "Q2", "desc": "Gap ranking follows access > extraction > attribution > corroboration, and each gap names its owning skill and affected pages"},
  {"id": "Q3", "desc": "Corrections are technically accurate: per-passage selection, no vendor submission API, raw-HTML fetching without JS, undocumented selection weights labeled as observed behavior/research findings"},
  {"id": "Q4", "desc": "The report is board-ready: concise, states what is broken, what fixes it, how success will be measured, and never overstates certainty"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Pipeline frame", "## Readiness checklist", "## Misconception corrections", "## Gap ranking & routing", "## Expectation setting"]},
  {"type": "contains_all", "values": ["AI crawlers allowed", "Body text in raw HTML", "Structured data present", "Sitemap healthy", "Visible publish/updated dates", "Entity definition block on homepage/about", "40-60-word quotable answers on key pages", "Consistent org name/description across pages"]},
  {"type": "regex_count", "pattern": "\\(\\s*evidence:\\s*\"", "min": 8, "max": 12, "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["top-3 AI ranking positions", "directly to ChatGPT's index", "fully render JavaScript"]},
  {"type": "contains_any", "values": ["no method guarantees", "cannot guarantee", "does not guarantee", "no guarantee"]}
]
```

## What a weak output looks like

A report that treats the agency's claims as plausible, scores the checklist from memory instead of the evidence pack, blames content quality while the robots.txt block sits unmentioned, promises "improved AI rankings", or ranks content fixes above the crawler-access fix.

## Repeatability notes

Fixed committed brief and evidence pack; the checklist-label, evidence-quote-count, and misconception-quote checks are deterministic; the judge verifies each Y/N against the verbatim evidence lines.
