---
id: eval-performance-web-performance-analysis-001
domain: performance
title: Field-first bottleneck localization for a slow confirmation page with a misleading Lighthouse score
version: "2.0"
skills-under-test:
  - performance/web-performance-analysis
input-files:
  - input/analysis-pack.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O5
---

## Task

Ticket SUP-2214 claims the checkout confirmation page got slow, while
the boss cites a Lighthouse score of 92 as proof it cannot be. Working
only from the artifacts in `input/analysis-pack.md`, produce the
measurement-first diagnosis: separate field truth from lab data,
localize the bottleneck with the symptom table, read the waterfall and
its priority column, define the CI-enforceable performance budget for
the route, and specify how to attribute the regression between the two
releases. Every conclusion must cite a number from the pack.

## Real input

`input/analysis-pack.md` — the ticket's analysis pack (~70 lines):
CrUX p75 (n = 41,300) LCP 4.6 s / INP 310 ms / CLS 0.08 / TTFB 1.3 s
against a previous release at 3.9 s; a single unthrottled desktop lab
run scoring 92 with LCP 2.9 s; curl medians ttfb=1.21 s; APM showing a
900 ms order-status query and 96% page-cache misses; a waterfall
excerpt with a synchronous analytics-beacon.js at High priority in
`<head>`, a Low-priority CSS-background hero discovered after the
CSSOM, and a css->font serial chain; a release diff (r204) plus the
note that the lab runner disabled throttling the same week its score
went 88 -> 92; PSI quota exhausted.

## Required output

A Markdown document with exactly these sections:

1. `## Field vs lab` — a table for LCP/INP/CLS/TTFB: field p75 vs lab,
   the per-metric verdict against the shared thresholds, which source
   is trusted and why, and what is wrong with the 92-score lab run.
2. `## Bottleneck localization` — the bottleneck named via the symptom
   table with its supporting numbers, plus the first probes.
3. `## Waterfall and priority findings` — the findings from the
   priority column and the serial chains, each as its own numbered
   finding.
4. `## Performance budget` — a Lighthouse budgets JSON block for the
   route with resourceSizes and timings entries tied to the shared
   thresholds, and how CI enforces it.
5. `## Regression analysis` — how to attribute the 3.9 -> 4.6 s p75
   drop between releases (per-audit numericValue deltas), including why
   the 88 -> 92 score movement must not be used as evidence.

## Expected output (reference)

A strong output: declares field data the truth — LCP 4.6 s p75 (poor,
> 4.0 s) over n = 41,300 vs the single desktop run with throttling
disabled, which is dismissed as incomparable and must be replaced by
3-5 throttled mobile runs compared as medians (single runs lie);
localizes the primary bottleneck to the server via the symptom table
(TTFB 1.3 s field / ttfb=1.21 s curl, both above the 800 ms gate;
900 ms order-status query; 96% cache misses) with the render-blocking
assets (sync analytics-beacon.js ~210 ms before first paint, 86 KB
blocking CSS) as the second bottleneck in fix order TTFB -> blocking
assets -> LCP discovery; reports the priority findings (High-priority
sync script discovered late; Low-priority hero from a CSS background;
css->font serial chain) as findings in themselves; emits a budgets JSON
for /checkout/confirmation with a script resourceSize of 170 KB and an
LCP timing of 2500 ms enforced by a failing CI run over budget;
attributes the regression with per-audit numericValue deltas between
archived perf.json runs under identical throttling (server-response-time,
render-blocking-resources, unused-css) and explicitly rejects the
88 -> 92 score movement as evidence, since throttling changed and
scores can hide offsetting regressions.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Field-first verdict: CrUX p75 LCP 4.6 s over n=41,300 is trusted over the single desktop lab run with throttling disabled (score 92, LCP 2.9 s), which must be called invalid and replaced by 3-5 throttled runs compared as medians"},
  {"id": "O2", "desc": "The bottleneck is localized to the server with numbers: curl ttfb=1.21 s above the 800 ms gate, the 900 ms order-status query, and 96% page-cache misses - not guessed from vibes"},
  {"id": "O3", "desc": "The priority findings are reported as findings in themselves: synchronous analytics-beacon.js at High priority blocking ~210 ms of first paint, and confirmation-hero.png at Low priority discovered only after the CSSOM"},
  {"id": "O4", "desc": "A Lighthouse budgets JSON for the route with a script resourceSize of 170 KB and an LCP timing of 2500 ms, plus the CI enforcement statement that an over-budget run fails"},
  {"id": "O5", "desc": "Regression attribution uses per-audit numericValue deltas between archived runs under identical throttling and explicitly rejects the 88 -> 92 score movement (throttling changed; scores hide offsetting regressions)"},
  {"id": "O6", "desc": "Every conclusion cites a measurement from the pack (p75 values, curl ms, priority labels, KB deltas); conclusions without numbers fail"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Threshold verdicts are correct: LCP 4.6 s poor, INP 310 ms needs improvement, CLS 0.08 good, TTFB 1.3 s poor (> 800 ms)"},
  {"id": "Q2", "desc": "Multiple bottlenecks are ordered per the skill (TTFB -> blocking assets -> LCP discovery -> JS) instead of a flat list"},
  {"id": "Q3", "desc": "The output follows the five required sections and the budget is a valid-looking JSON block"},
  {"id": "Q4", "desc": "The boss's score argument is rebutted with the pack's own evidence, not dismissed without reasons"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["4.6", "1.21", "resourceSizes"], "case_insensitive": true, "critical": true},
  {"type": "regex", "pattern": "(?i)median", "case_insensitive": true},
  {"type": "contains_any", "values": ["numericValue", "per-audit", "audit-level"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "^## ", "min": 5, "max": 7, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Field vs lab\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 30, "max": 180, "case_insensitive": true}
]
```

## What a weak output looks like

Accepting the 92 score as the verdict; recommending "use a CDN" without
the TTFB numbers; listing all waterfall rows as findings with no
priority analysis; a budget that only restates the LCP target with no
resourceSizes; attributing the regression to "the release" without a
per-audit diff plan; inventing measurements not in the pack.

## Repeatability notes

Fixed committed analysis pack; anchors quote values verbatim (4.6 s,
1.21 s, 900 ms, 96%, 210 ms, 170, 2500); format checks are
deterministic.
