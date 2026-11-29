---
id: eval-performance-core-web-vitals-001
domain: performance
title: Metric-by-metric CWV diagnosis of a listing page from a p75 field and lab report
version: "2.0"
skills-under-test:
  - performance/core-web-vitals
input-files:
  - input/metric-report.md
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

The "Summer Sale" listing page is failing its Core Web Vitals review.
Using the report in `input/metric-report.md`, diagnose each metric the
way the vitals playbook requires: classify every field p75 against the
exact thresholds, break the LCP value into its four phases and fix the
DOMINANT phase only, break the worst interaction into its three INP
phases, attribute every layout shift to its source node, and set up the
field monitoring that would have caught this. Do not prescribe fixes for
phases that are not dominant; do not invent measurements.

## Real input

`input/metric-report.md` — a field + lab report (~75 lines): CrUX p75
LCP 4.1 s / INP 240 ms / CLS 0.12 / TTFB 0.42 s; the LCP element is an
AVIF hero injected client-side by promo.js after an API round trip,
with the four-phase split (TTFB 420 ms, load delay 1,930 ms, load time
610 ms, render delay 640 ms); the add-to-cart interaction split into
input delay 60 ms / processing 180 ms / presentation 40 ms, dominated
by a synchronous 1,400-row promotion recalculation; three CLS sources
with contributions (unreserved promo-strip iframe 0.07, font swap 0.04,
image dimensions 0.01); no vitals endpoint exists.

## Required output

A Markdown document with exactly these sections:

1. `## Metric classification` — a table: metric, field p75, threshold
   band (good / needs improvement / poor) using the exact gate values
   (LCP 2.5/4.0 s, INP 200/500 ms, CLS 0.1/0.25, TTFB 800 ms).
2. `## LCP diagnosis` — the element, the four-phase table with ms
   values, the dominant phase named, and the fix that the dominant
   phase maps to.
3. `## INP diagnosis` — the tracked interaction, its three phases with
   ms values, the dominant phase, and the targeted fix for it.
4. `## CLS attribution` — each source node with its contribution and
   the matched fix (reserved space, metric-compatible font fallback).
5. `## Monitoring plan` — the web-vitals instrumentation to ship and
   what to alert on at p75.

## Expected output (reference)

A strong output: classifies LCP 4.1 s as poor, INP 240 ms and CLS 0.12
as needs improvement, TTFB 0.42 s as good; names load delay (1,930 ms)
as the dominant LCP phase and prescribes the discovery fix — preload the
promo hero with fetchpriority=high once the URL is predictable, or SSR/
prerender the promo element so the image is discoverable in the HTML —
while explicitly rejecting further image compression (load time is only
610 ms, and the team already burned two sprints on it); names processing
time (180 ms) as the dominant INP phase and prescribes splitting or
deferring applyPromotions() out of the click handler (per-row yields or
scheduling the recalculation off the interaction); reserves the
promo-strip slot and applies a size-adjust metric-compatible fallback
for the heading font; ships onLCP/onINP/onCLS reporting via
navigator.sendBeacon('/vitals', ...) with p75 drift alerts against the
gates.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "LCP 4.1 s has load delay (1,930 ms) as the dominant phase - the diagnosis must target discovery (preload/fetchpriority, SSR/prerender the client-injected promo hero) and explicitly reject further image compression since load time is only 610 ms; a generic 'compress the hero' fix fails"},
  {"id": "O2", "desc": "The add-to-cart interaction is dominated by processing time (180 ms) from applyPromotions() recalculating 1,400 rows synchronously in the click handler - the fix must split/defer that work out of the handler"},
  {"id": "O3", "desc": "CLS source #promo-strip iframe injected above the grid without reserved height (contribution 0.07) - the fix must reserve the slot before injection, never 'load the ad later' alone"},
  {"id": "O4", "desc": "The heading font swap (contribution 0.04) needs a metric-compatible fallback (size-adjust), matching the fallback-metrics cause"},
  {"id": "O5", "desc": "Classification must apply the exact bands: LCP 4.1 s = poor (> 4.0 s), CLS 0.12 = needs improvement (0.1-0.25), INP 240 ms = needs improvement (200-500 ms), TTFB 0.42 s = good (<= 800 ms)"},
  {"id": "O6", "desc": "The monitoring plan must add onLCP/onINP/onCLS from web-vitals reporting to an endpoint via navigator.sendBeacon('/vitals', ...) with alerting on p75 drift against the gates - not 'check CrUX monthly'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All numbers cited come from the report; nothing invented (no made-up Lighthouse scores or byte sizes)"},
  {"id": "Q2", "desc": "Fixes are mapped to the DOMINANT phase/source per metric; non-dominant phases are acknowledged but not prescribed"},
  {"id": "Q3", "desc": "The output follows the five required sections with the phase tables filled from the report"},
  {"id": "Q4", "desc": "The note that two sprints of image compression already failed is used as evidence against another compression cycle"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?i)load delay", "case_insensitive": true, "critical": true},
  {"type": "regex", "pattern": "(?i)1,?930\\s*ms", "case_insensitive": true},
  {"type": "contains_all", "values": ["sendBeacon", "metric-compatible"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "^## ", "min": 5, "max": 7, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## LCP diagnosis\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 40, "max": 220, "case_insensitive": true}
]
```

## What a weak output looks like

"Improve LCP by optimizing the image" (wrong phase — load time is 610 ms
of 3.6 s); classifying CLS 0.12 or INP 240 ms as poor; splitting the
entire handler instead of naming processing time as the phase; treating
all three CLS sources as one fix; proposing a monitoring plan that just
re-checks CrUX next quarter.

## Repeatability notes

Fixed committed report; all anchors quote numbers verbatim from it;
format checks are deterministic (phase vocabulary, ms values, section
structure).
