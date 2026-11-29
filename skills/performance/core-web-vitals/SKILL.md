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
