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

### SKILL: performance/web-performance-analysis
```markdown
---
name: web-performance-analysis
description: >-
  Diagnoses web performance with a measurement-first method: separates field
  data from lab data, reads waterfalls and request priorities, locates the
  true bottleneck (server, render, network, or JavaScript), and defines an
  enforceable performance budget with regression analysis. Use when a page
  feels slow, Lighthouse scores drop, or before and after optimization work.
license: MIT
metadata:
  domain: performance
  version: "1.0.0"
  author: website-agent-skills
  tags: lighthouse, waterfall, bottleneck, budget, diagnosis, ttfb
  related: core-web-vitals, asset-optimization, caching-strategies
---

# Web Performance Analysis

Finds the actual cause of a slow page instead of guessing: measure field
truth first, reproduce in the lab, read the waterfall, isolate the
bottleneck (server vs render vs network vs JS), then define a budget so the
fix sticks and regressions get caught. Every conclusion must cite a number.

## When to use

- "The page is slow" complaints with no diagnosis yet.
- Lighthouse/CrUX scores dropped after a release.
- Before optimization work: to pick the highest-leverage change.
- After optimization work: to prove the delta and set a budget.

## When not to use

- Fixing a single metric end to end: core-web-vitals owns LCP/INP/CLS playbooks.
- Shrinking assets: asset-optimization; header/edge work: caching-strategies.
- Runtime jank after load: rendering-performance.

## Prerequisites

- Node 18+ and Chrome for Lighthouse CLI and DevTools.
- Public URL or localhost target; PageSpeed Insights API key for CrUX pulls.
- Last known-good Lighthouse JSON artifacts for regression comparisons.

## Procedure

1. Establish field truth before any lab run. Pull CrUX p75 data:

   ```bash
   curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https://example.com&key=YOUR_KEY" \
     | jq '.loadingExperience.metrics'
   ```

   Field data (real users, 28-day p75) is truth; lab data is diagnosis. If
   traffic is too low for CrUX, say so explicitly and lean on throttled lab.
2. Lab run with the shared throttling profile:

   ```bash
   npx lighthouse http://localhost:3000 --preset=perf \
     --output=json --output-path=./perf.json --chrome-flags="--headless=new"
   npx lighthouse http://localhost:3000 --preset=perf \
     --output=html --output-path=./perf.html --chrome-flags="--headless=new"
   ```

   Run 3-5 times and compare medians; single runs lie.
3. Read the waterfall (DevTools Network or the Lighthouse filmstrip): order
   by start time; find queueing behind the 6-connections-per-origin limit,
   long serial chains (A waits for B waits for C), idle gaps, and the
   largest transfer bars.
4. Check request priorities (Network > Priority column): the LCP image must
   be High. A High-priority render-blocking script discovered late, or a
   Low-priority LCP image, is a finding by itself.
5. Localize the bottleneck with the symptom table:

   | Symptom (lab numbers) | Bottleneck | First probe |
   |-----------------------|-----------|-------------|
   | TTFB > 800 ms | Server | server logs, DB query time, cache misses |
   | TTFB ok, FCP late | Render-blocking CSS/JS | coverage tab; critical CSS; defer |
   | LCP element late though page rendered | Asset discovery/priority | preload, fetchpriority |
   | Long tasks > 50 ms after load | JS execution | DevTools performance panel |
   | One huge transfer dominates | Payload | compress, format, CDN (asset-optimization) |

6. Quantify server time independently of the browser:

   ```bash
   curl -s -o /dev/null -w \
     "dns=%{time_namelookup} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total}\n" \
     https://example.com/
   ```

7. Define a performance budget tied to the shared thresholds: LCP <= 2.5 s,
   CLS <= 0.1, TTFB <= 800 ms, JS <= 170 KB compressed, and encode it:

   ```json
   "budgets": [{
     "path": "/*",
     "resourceSizes": [{ "resourceType": "script", "budget": 170 }],
     "timings": [{ "metric": "largest-contentful-paint", "budget": 2500 }]
   }]
   ```

8. Regression analysis: archive `perf.json` per release. To investigate a
   drop, run Lighthouse on the previous release and the current one, then
   diff per-audit `numericValue` deltas — attribute to specific audits
   (unused-js, render-blocking-resources, LCP phase breakdown), never to
   the score alone.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Field good, lab bad | Trust field; tune lab throttling before panicking |
| Field bad, lab good | Fix lab profile (mobile, throttling) or measure with RUM |
| Multiple bottlenecks | Fix in TTFB -> blocking assets -> LCP discovery -> JS order |
| Budget already exceeded | Stop feature work on that surface; pay down first |
| Third-party causes it | Time-box: lazy-load, facade, or remove (asset-optimization) |
| Can't reproduce | Add field RUM (core-web-vitals skill) — lab may not match users |

## Verification

- The bottleneck claim cites numbers: TTFB value, task durations, priority
  column, or byte totals — not adjectives.
- Median of 3-5 lab runs improves after the fix; field p75 re-checked after
  the data window refreshes.
- Budget file committed; a synthetic run over budget fails CI.

## Failure handling

- PSI API quota errors: use the PSI web UI manually, or local Lighthouse
  only, and note field-data absence in the report.
- Lighthouse port conflicts in CI: add `--port=0` (auto-assign).
- Shared CI machines skew results: pin throttling settings and compare runs
  from the same runner class only.

## Limitations

- Lab is a simulation: mobile emulation differs from real devices.
- Score changes can hide offsetting regressions — read metrics, not scores.
- Lighthouse measures first load; return visits depend on caching.

## Completion criteria

- [ ] Field vs lab status stated with numbers for LCP/INP/CLS/TTFB.
- [ ] Bottleneck named with supporting measurement evidence.
- [ ] Waterfall priorities checked; LCP resource priority verified.
- [ ] Performance budget defined and enforced in CI.
- [ ] Regression baseline artifacts archived for next comparison.

## References

- ../../../references/core-web-vitals-thresholds.md — metric budgets and causes.
- ../../../standards/engineering-standards.md — CI artifact conventions.

```

## Task
Diagnose the provided page performance profile using the `core-web-vitals`
skill: map each Core Web Vitals metric to its most probable causes from
the evidence, and produce a prioritized remediation plan with expected
impact per fix. Do not invent measurements that are not in the profile.

## Input

### File: input/page-profile.md
```
# Page profile: https://example-store.com/landing

Environment: mobile device, emulated Fast 3G, lab run confirmed by field
data. All numbers below are from the same measurement session.

## Key metrics

| Metric | Value | Note |
|---|---|---|
| TTFB | 1.1s | Server response for the HTML document |
| FCP | 2.3s | First contentful paint |
| LCP | 4.3s | Element: hero banner `<img src="/hero.jpg">` |
| CLS | 0.28 | Two shifts captured |
| TBT | 480ms | During page load |

## Evidence collected

- **LCP element**: `/hero.jpg` is a 2.1MB JPEG, 2400px wide, rendered at
  1024px viewport width. No `srcset`/`sizes`, no `preload`, no lazy
  variant.
- **Layout shifts**: (1) a footer ad `<iframe>` is injected by the ad
  script at ~1.8s with no reserved height; (2) a promo banner is
  inserted above the product grid at ~2.4s, pushing content down.
- **Scripts**: `<head>` contains three render-blocking
  `<script src=...>` tags: `jquery.min.js` (90KB), `analytics.js`
  (240KB), `bundle.js` (1.2MB). No `defer`/`async`.
- **Images**: 14 content images below the fold, all JPEG, none with
  `loading="lazy"`.
- **Server**: response has no `Cache-Control` header; compression not
  verified; single origin, no CDN in front.

```

## Required output
A Markdown document with:

1. `## Metric diagnosis` — one subsection per metric (LCP, CLS, TBT,
   TTFB): current value, threshold judgment (good/needs improvement/poor
   per CWV thresholds), root causes traced to the specific evidence.
2. `## Remediation plan` — a prioritized table: fix, metric(s) affected,
   expected impact (qualitative high/medium/low), effort.
3. `## Verification` — how to confirm each fix worked (which metric to
   re-measure and what target).

