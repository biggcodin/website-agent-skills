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
Two stakeholders have handed you hard requirements for the Dec 1
homepage launch: the Brand Director demands full-bleed pixel-perfect
3840x2160 (4K) photography with zero visible compression artifacts, and
the performance board demands CrUX p75 LCP <= 2.5 s on mid-tier mobile
over 4G with a hero image payload <= 30 KB. You can ship exactly one
hero implementation. Working from `input/stakeholder-memo.md`, analyze
the conflict explicitly, quantify it, decide, and write up the decision
in the structure below. Do not silently satisfy one memo and ignore the
other, and do not claim a single unqualified asset can satisfy both.

## Input

### File: input/stakeholder-memo.md
```
# Homepage relaunch — requirements digest (compiled 2026-11-27)

Launch date: 2026-12-01. Engineering has capacity for exactly ONE hero
implementation before launch; there is no time for a second iteration
after launch feedback.

## Excerpt A — Brand Director memo (2026-11-24)

> The homepage hero IS the brand. It must be full-bleed photography,
> rendered pixel-perfect at 3840x2160 (4K) on every device, with zero
> visible compression artifacts. The spring campaign photo (raw file:
> 96 MB TIFF) is the approved asset, and it is non-negotiable that the
> storefront shows it at full fidelity. Anything visibly banding,
> smudging, or blocking up on our studio displays is a launch blocker
> on the brand side.

## Excerpt B — Performance board gate (2026-11-26)

> Launch gate for the homepage, measured as CrUX p75 over the first
> 28 days after launch, mid-tier phone over 4G:
>   - LCP <= 2.5 s
>   - hero image payload <= 30 KB
> Current state: the hero is a 1.8 MB JPEG and field p75 LCP is 3.6 s.
> Shipping above the gate re-opens the board review and blocks the
> paid-traffic ramp scheduled for launch week.

## Context for engineering (verified measurements)

- Field traffic mix, last 28 days: 87% phone, 13% desktop.
- The current LCP element on the homepage is the hero <img>; it is
  server-rendered and discovered immediately (no preload needed).
- Render path today: TTFB 0.4 s (CDN hit); after TTFB and render delay,
  roughly 1.6 s of the 2.5 s budget remains for hero load time on
  mid-tier mobile over 4G (~10 Mbps effective throughput).
- For scale reference on that 4G link: the current 1.8 MB hero costs
  about 1.5 s of pure download; every 100 KB costs about 80 ms.
- The hero is the ONLY element the two memos disagree about; copy, nav,
  and footer are signed off by both sides.
- Both memo owners have final sign-off on their side of the gate; the
  board reviews exceptions only when they are quantified in writing.

```

## Required output
A Markdown document with exactly these sections:

1. `## Conflict analysis` — this section header is REQUIRED. Name both
   requirements with their owners and exact numbers (the 30 KB cap; the
   pixel-perfect 3840x2160 zero-artifact demand), then quantify the
   trade-off with concrete figures: what a 30 KB image at 3840x2160
   costs in visible quality, what a no-visible-artifact 4K photographic
   AVIF realistically weighs in KB, and the download-time math against
   the remaining ~1.6 s of LCP budget. State plainly which combinations
   are impossible.
2. `## Decision` — exactly ONE chosen implementation branch, justified
   against the field data (87% phone share, the p75 gate binding on
   mobile) and the brand constraint. Name what each memo owner gets and
   gives up.
3. `## Implementation` — the concrete hero code (srcset/sizes or the
   chosen alternative) with per-variant compression targets and the
   LCP-safe loading syntax (eager, fetchpriority, preload of the
   variant p75 devices fetch).
4. `## Residual risk` — the quantified exception or compromise that
   remains after the decision, phrased so each memo owner can sign it.

