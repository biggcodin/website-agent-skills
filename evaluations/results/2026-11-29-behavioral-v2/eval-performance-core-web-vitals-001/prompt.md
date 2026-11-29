# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: performance/core-web-vitals
```markdown
---
name: core-web-vitals
description: >-
  Diagnoses and fixes Core Web Vitals regressions metric by metric: LCP
  element discovery and phase breakdown, INP long-task and interaction
  analysis, and CLS shift-source debugging, plus field monitoring setup.
  Use when CrUX or Lighthouse shows Poor LCP, INP, or CLS, or users report
  slow or visually janky pages.
license: MIT
metadata:
  domain: performance
  version: "1.0.0"
  author: website-agent-skills
  tags: lcp, inp, cls, core-web-vitals, monitoring, diagnosis
  related: web-performance-analysis, rendering-performance, asset-optimization
---

# Core Web Vitals Diagnosis and Fixes

Turns a bad metric into a specific fix: identify the exact LCP element and
which phase ate the time, find the interactions and long tasks that blow the
INP budget, and trace layout shifts to their source nodes. Thresholds and
cause tables come from the shared reference; this skill adds the element and
task level diagnosis steps.

## When to use

- CrUX/PSI or RUM shows a metric Poor (or trending worse) at p75.
- A release regressed one vital while others held steady.
- Setting up ongoing vitals monitoring for the first time.

## When not to use

- No metric identified yet, general "slow page": web-performance-analysis.
- Runtime interaction jank without a clear INP framing: rendering-performance.
- Payload reduction work: asset-optimization (feeds LCP).

## Prerequisites

- Node 18+, Chrome, the running app; field data source (CrUX, PSI, RUM).
- The shared thresholds reference (see References) for gate values.
- DevTools Performance panel for interaction and shift debugging.

## Procedure

1. Classify the problem against field thresholds (p75): LCP good <= 2.5 s /
   poor > 4.0 s; INP good <= 200 ms / poor > 500 ms; CLS good <= 0.1 /
   poor > 0.25. Name the failing metric(s) before touching anything.
2. LCP — identify the element and phase split:

   ```js
   new PerformanceObserver((list) => {
     const e = list.getEntries().at(-1);
     console.log('LCP:', e.startTime, e.element, e.url ?? 'inline');
   }).observe({ type: 'largest-contentful-paint', buffered: true });
   ```

   Split the value into TTFB, load delay, load time, render delay (the
   Lighthouse LCP-phase audit or web-vitals attribution does this); the
   largest phase names the fix row below.

   | LCP phase dominating | Fix |
   |----------------------|-----|
   | TTFB | cache/SSR the HTML (caching-strategies), faster origin |
   | Load delay | `<link rel="preload" as="image" href="hero.avif" fetchpriority="high">`; `<img loading="eager" fetchpriority="high">` |
   | Load time | smaller/right-sized image (asset-optimization), CDN |
   | Render delay | defer blocking CSS/JS, inline critical CSS |

3. INP — find the bad interaction and its tasks:

   ```js
   new PerformanceObserver((list) => {
     for (const t of list.getEntries()) console.log(t.name, t.duration);
   }).observe({ type: 'longtask', buffered: true });
   ```

   Record a trace in DevTools (Performance > Interactions track) while
   clicking the slow control: measure input delay, processing time,
   presentation delay. Fixes: split long handlers (rendering-performance),
   reduce hydration/JS on the route, virtualize huge lists, defer
   non-critical work out of the handler.
4. CLS — attribute shifts to source nodes:

   ```js
   new PerformanceObserver((list) => {
     for (const e of list.getEntries()) {
       if (e.hadRecentInput) continue;
       console.log('shift', e.value, e.sources.map((s) => s.node));
     }
   }).observe({ type: 'layout-shift', buffered: true });
   ```

   Also: DevTools Performance > Experience > Layout Shifts shows the
   culprit elements. Fixes: reserve space (`width`/`height` or
   `aspect-ratio: 16 / 9;` on media and embeds), load fonts with metric-
   compatible fallbacks, reserve slots for ads/banners, never inject
   content above existing content.
5. Apply fixes for the dominant phase/source only; one variable per fix
   cycle so attribution stays honest.
6. Re-verify in lab: `npx lighthouse http://localhost:3000 --preset=perf
   --output=json` — compare the metric, not the score.
7. Set up field monitoring so regressions surface in days, not months:

   ```js
   import { onLCP, onINP, onCLS } from 'web-vitals';
   const send = (m) => navigator.sendBeacon('/vitals', JSON.stringify(m));
   onLCP(send); onINP(send); onCLS(send);
   ```

   Route reports to analytics and alert on p75 drift against the gates.

## Decision guidance

| Situation | Action |
|-----------|--------|
| LCP is a web font | font-display + preload + subset (asset-optimization) |
| LCP is a client-rendered hero | SSR or prerender the shell; inline critical CSS |
| INP bad only on click-heavy pages | Profile the handler; split/schedule work |
| INP bad site-wide | Route-level JS reduction first, then handler micro-fixes |
| Shifts only with user input | Excluded by `hadRecentInput`; fix only input-less shifts |
| No CrUX data (low traffic) | Add RUM from step 7; gate on lab medians meanwhile |

## Verification

- Failing metric reproduced before the fix and improved after, with medians
  of 3-5 lab runs and the LCP phase / shift source / interaction trace that
  justified the change.
- After 28 days, field p75 crosses back into the Good band (or a documented
  improvement trend is visible in RUM).
- Monitoring endpoint receiving vitals payloads in production.

## Failure handling

- Cannot reproduce the field regression in lab: instrument RUM with
  attribution and wait for a percentile breakdown; do not ship blind fixes.
- INP poor but no long tasks: look at input delay (main thread blocked by
  third-party) and presentation delay (large style/DOM recalculation).
- CLS sources listed as `null` (nodes removed): re-run with attribution
  build of web-vitals, which logs selectors at shift time.

## Limitations

- INP has no perfect lab equivalent — TBT is a proxy; field is the verdict.
- LCP element can change during load; capture the final entry (`at(-1)`).
- CrUX lacks per-route granularity — only RUM gives page-level truth.

## Completion criteria

- [ ] Failing metric(s) named with field p75 values vs thresholds.
- [ ] Element/phase (LCP), interaction/tasks (INP), or source nodes (CLS)
      identified with evidence.
- [ ] Fix applied and lab median improved for the target metric.
- [ ] Monitoring reporting vitals to an analytics endpoint.
- [ ] Follow-up date set to re-check field data after the refresh window.

## References

- ../../../references/core-web-vitals-thresholds.md — thresholds, causes, hints.
- ../../../standards/engineering-standards.md — monitoring/alerting conventions.

```

## Task
The "Summer Sale" listing page is failing its Core Web Vitals review.
Using the report in `input/metric-report.md`, diagnose each metric the
way the vitals playbook requires: classify every field p75 against the
exact thresholds, break the LCP value into its four phases and fix the
DOMINANT phase only, break the worst interaction into its three INP
phases, attribute every layout shift to its source node, and set up the
field monitoring that would have caught this. Do not prescribe fixes for
phases that are not dominant; do not invent measurements.

## Input

### File: input/metric-report.md
```
# Field + lab report — Product listing page "Summer Sale" (m.example.com/sale)

Sources: CrUX 28-day p75 (phone, 2026-11-22 refresh) and local Lighthouse
medians (5 runs, mobile throttling) with web-vitals attribution build.
All numbers below are as captured; nothing has been rounded upward.

## 1. Field data (CrUX p75, n = 128,400)

| Metric | p75    |
|--------|--------|
| LCP    | 4.1 s  |
| INP    | 240 ms |
| CLS    | 0.12   |
| TTFB   | 0.42 s |

## 2. LCP (lab, median of 5 runs: 3.9 s)

LCP element: `<img src="/img/promo-hero.avif" alt="Summer sale banner">`
injected into `.promo-slot` by promo.js after it fetches
`/api/promo-config` (client-side injection; the server HTML contains only
the empty slot, so there is no preload hint possible today).

LCP phase breakdown (web-vitals attribution, median):

| Phase        | Time      | What it contains |
|--------------|-----------|------------------|
| TTFB         | 420 ms    | CDN hit on the HTML |
| Load delay   | 1,930 ms  | promo.js download + execute + /api/promo-config round trip before the image URL even exists |
| Load time    | 610 ms    | image bytes (92 KB AVIF) over throttled 4G |
| Render delay | 640 ms    | render-blocking main.css (86 KB) + sync tag-manager.js delay first paint of the slot |

Dominant phase: load delay (1,930 ms) — more than 3x the load time.

## 3. INP (field p75 240 ms; worst lab interaction 280 ms)

Tracked interaction: "Add to cart" click on any listing row.

| Phase              | Time    | What it contains |
|--------------------|---------|------------------|
| Input delay        | 60 ms   | main thread partially busy |
| Processing time    | 180 ms  | applyPromotions() recalculates prices synchronously across all 1,400 listing rows inside the click handler |
| Presentation delay | 40 ms   | style/layout of the updated rows |

Long tasks after load: applyConfig 96 ms (promo config application);
no other tasks over 50 ms. TBT (lab): 310 ms.

## 4. CLS (field p75 0.12; lab 0.11)

Shift sources (DevTools > Experience > Layout Shifts, all
hadRecentInput = false):

| Source | Contribution | Behavior |
|--------|--------------|----------|
| `#promo-strip` iframe injected above the product grid | 0.07 | injected 1.2 s after LCP with no reserved height; pushes the entire grid down |
| Heading font swap ("Playfair Display" vs fallback) | 0.04 | fallback metrics differ; no size-adjust override |
| Product grid images before dimensions applied | 0.01 | brief 1-row jump |

## 5. Notes

- No vitals endpoint exists yet; nothing reports LCP/INP/CLS from real
  users beyond CrUX aggregates.
- The team has been recompressing the hero AVIF for two sprints; load
  time barely moved (640 ms -> 610 ms) and field LCP did not move.

```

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

