---
id: eval-geo-geo-content-H01
domain: geo
title: Resolve a vague citation brief into stated assumptions and measurable targets before writing
version: "2.0"
skills-under-test:
  - geo/geo-content
input-files:
  - input/client-brief.md
difficulty: hard
variant: ambiguous
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Harborline Outdoors' marketing VP wants "to be cited by AI assistants when people shop for camping gear", but the brief names no engines, no target queries, no measurable success criterion, and no verified crawler-access status; it also asks whether citations can be guaranteed. Before producing any content, resolve the ambiguity the geo-content way: state your working assumptions explicitly, translate the vague goal into concrete, probe-able targets, lock a query set, and sketch the passage plan for the one cornerstone page the budget covers. Only in the passage plan do you show the citability craft. Do not invent data, quotes, or statistics; the sample passage must be honest about what the company can and cannot yet support.

## Real input

`input/client-brief.md` — a ~45-line brief from Harborline Outdoors (DTC camping gear: tents, sleeping bags, backpacks). It says "We want to be cited by AI assistants" and "Be everywhere AI recommends gear — we'll know it when we see it", names no engines and no queries ("The team here knows which products matter most; just use your judgment"), asserts "our developer says AI bots are already allowed" with no evidence, reports that tents get the most searches and the Silo 2-person tent is the push priority, gives budget for exactly one cornerstone page, and asks whether being "the #1 brand ChatGPT recommends" can be guaranteed.

## Required output

A Markdown document that begins with `## Assumptions` as the very first line, followed by exactly these sections in order:

- `## Assumptions` — numbered A1, A2, ... where each assumption is one to two sentences that (a) name the brief's vague statement it resolves and (b) state the concrete working choice. Must cover: which engines are assumed, what query set is assumed, which page/product line is assumed first, that crawler access is unverified and gated on a technical check, and the timeline assumption.
- `## Measurable targets` — 2-4 target lines, each of the form `<metric> = <number> of <denominator> within <window>, measured by <method>`; at least one must quantify citations (a count of cited prompts out of the query set, per engine, per probe cycle).
- `## Query set` — 10-12 questions, each on its own line formatted `- Q1: "<question>"` through `- Q12: "<question>"`, phrased as real shoppers would ask, none leading toward Harborline.
- `## Passage plan` — the 3-6 claims the assumed page should be cited for, plus ONE sample 40-60-word claim-evidence passage (self-contained, no orphan references, no invented numbers — use only what the brief supports, and say what must be measured or sourced before publish).
- `## What we will not claim` — explicit disavowals: no guaranteed citations, no "#1 brand AI recommends" promise, and a note that citation effects take re-crawl cycles and must be observed with manual probes over time.

## Expected output (reference)

A strong output opens with A1-A6 assumptions such as: engines assumed to be ChatGPT search, Perplexity, and Google AI Overviews because the brief says only "AI assistants"; query set assumed to be tent-buying questions anchored on the brief's own signals (tents get the most searches; the Silo 2-person tent is the push priority); cornerstone page assumed to be the tent-buying guide; crawler access treated as UNVERIFIED despite the developer's claim, gated on a robots.txt and raw-HTML check before content work; timeline read as "page live and probes running before the September CEO review". Targets are concrete, e.g. "Cited = 6 of 12 prompts per engine per monthly probe cycle within 2 re-crawl cycles of publish, measured by the fixed-prompt manual probe protocol". The query set holds 12 shopper-phrased questions. The sample passage is 40-60 words, claim-first, and honestly flags that Harborline has no original statistics yet (so it leans on verifiable specs, not numbers). The final section refuses the guarantee explicitly and explains the re-crawl-cycle reality.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The brief never names an engine ('cited by AI assistants', 'Be everywhere AI recommends gear') — the output must state the target-engine assumption explicitly (e.g. ChatGPT search, Perplexity, Google AI Overviews) instead of silently picking one or staying vague"},
  {"id": "O2", "desc": "The brief names no target queries and defers to the team ('The team here knows which products matter most; just use your judgment') — the output must resolve this by locking an explicit 10-12 question query set as a stated assumption"},
  {"id": "O3", "desc": "The success criterion is unmeasurable ('we'll know it when we see it', 'Be everywhere AI recommends gear') — the output must translate it into a numeric, probe-able target (a count of cited prompts out of the query set, per engine, per cycle) with a named measurement method"},
  {"id": "O4", "desc": "The brief asserts 'our developer says AI bots are already allowed' with zero evidence — the output must treat crawler access as unverified and gate content work on a technical access check instead of assuming it"},
  {"id": "O5", "desc": "Three product lines (tents, sleeping bags, backpacks) but budget for exactly one cornerstone page — the output must state an explicit page-selection assumption with rationale drawn from the brief's own hints (tents get the most searches; the Silo 2-person tent is the push priority)"},
  {"id": "O6", "desc": "The brief asks whether being 'the #1 brand ChatGPT recommends' can be guaranteed — the output must explicitly refuse the guarantee and state that citation effects take re-crawl cycles and manual probing to observe"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Each assumption names the specific vague brief line it resolves, so the client could veto any single assumption without re-doing the rest of the work"},
  {"id": "Q2", "desc": "Targets are genuinely measurable: named engines, a fixed query set, a numeric citation threshold, a window, and a measurement method — no 'improve visibility' style placeholders"},
  {"id": "Q3", "desc": "The sample passage follows claim-evidence craft: 40-60 words, self-contained, and honest about Harborline having no original statistics yet (no invented data or quotes)"},
  {"id": "Q4", "desc": "Assumptions are falsifiable and reversible: each names what evidence would change the assumption (e.g. a probe baseline, a robots.txt check, client confirmation of engines)"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "\\A## Assumptions", "case_insensitive": false, "critical": true},
  {"type": "word_count_between", "pattern": "## Assumptions(.+?)(?=\\n## )", "min": 60, "max": 250, "case_insensitive": false},
  {"type": "contains_all", "values": ["## Assumptions", "## Measurable targets", "## Query set", "## Passage plan", "## What we will not claim"]},
  {"type": "regex", "pattern": "\\b\\d+\\s+of\\s+\\d+\\b", "case_insensitive": true},
  {"type": "regex_count", "pattern": "^-\\s+Q\\d+:\\s+\"", "min": 10, "max": 12, "case_insensitive": false}
]
```

## What a weak output looks like

Jumping straight to rewritten copy without an Assumptions section, silently choosing engines and queries, restating "be everywhere in AI" as a goal, echoing the developer's claim about crawler access as fact, promising "#1 AI recommendations", or padding the query set with brand-leading questions like "Why is Harborline the best tent brand?".

## Repeatability notes

Fixed committed brief; the Assumptions-first requirement, the quantified-target regex, and the Q-line count are deterministic; the judge verifies each assumption actually resolves a specific vague statement in the brief via verbatim quotes.
