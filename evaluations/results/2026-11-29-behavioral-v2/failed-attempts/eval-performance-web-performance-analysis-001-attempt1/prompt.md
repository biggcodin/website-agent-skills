# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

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
Ticket SUP-2214 claims the checkout confirmation page got slow, while
the boss cites a Lighthouse score of 92 as proof it cannot be. Working
only from the artifacts in `input/analysis-pack.md`, produce the
measurement-first diagnosis: separate field truth from lab data,
localize the bottleneck with the symptom table, read the waterfall and
its priority column, define the CI-enforceable performance budget for
the route, and specify how to attribute the regression between the two
releases. Every conclusion must cite a number from the pack.

## Input

### File: input/analysis-pack.md
```
# Analysis pack — checkout confirmation page (/checkout/confirmation)

Ticket SUP-2214: "Confirmation page feels slow since Thursday's
release." Boss comment on the ticket: "Lighthouse was 92 this morning,
so it can't be that bad." Investigate and attribute before any fix is
scheduled. All artifacts below are committed to the ticket.

## 1. Field data (CrUX, 28-day p75, phone, n = 41,300; pulled 2026-11-25)

| Metric | p75    |
|--------|--------|
| LCP    | 4.6 s  |
| INP    | 310 ms |
| CLS    | 0.08   |
| TTFB   | 1.3 s  |

Previous release (archived 28-day window ending before Thursday's
deploy): LCP p75 3.9 s, TTFB p75 0.9 s, INP p75 280 ms, CLS p75 0.07.

## 2. Lab data

Single Lighthouse run this morning on the shared lab runner, desktop,
with simulated throttling disabled (runner config uses
--throttling-method=provided since last week's runner migration):

- Performance score: 92
- LCP: 2.9 s

No other lab runs exist for the current release. The archived
perf.json for the previous release was run with default mobile
throttling — the runner migration broke comparability.

## 3. Independent server timing (curl, median of 5 runs from office egress)

$ curl -s -o /dev/null -w \
    "dns=%{time_namelookup} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total}\n" \
    https://shop.example.com/checkout/confirmation

median of 5: dns=0.01 tls=0.09 ttfb=1.21 total=2.84

Origin APM for the same route (last 24h):

- Confirmation render: order-status DB query averages 900 ms
  (was 220 ms before the release; the query gained a JOIN).
- Page-cache hit rate for the route: 4% (96% misses; the route is not
  in the page-cache allowlist).

## 4. Waterfall excerpt (DevTools, regenerated with mobile throttling)

| # | Resource                      | Start    | Priority | Note |
|---|-------------------------------|----------|----------|------|
| 1 | /checkout/confirmation (HTML) | 0 ms     | High     | TTFB 1.21 s dominates |
| 2 | /css/checkout.css             | 1,220 ms | High     | render-blocking; 86 KB (was 34 KB pre-release) |
| 3 | /vendor/analytics-beacon.js   | 1,225 ms | High     | synchronous <script> in <head>; ~210 ms main-thread block before first paint (moved from async end-of-body in release r204) |
| 4 | confirmation-hero.png         | 1,430 ms | Low      | CSS background image; discovered only after the CSSOM is built |
| 5 | /fonts/checkout-bold.woff2    | 1,510 ms | High     | waits on css #2 (serial chain: css -> font) |
| 6 | /js/confirmation.js           | 1,505 ms | Medium   | no defer; executes before LCP |

## 5. Release diff (what changed Thursday, r204)

- analytics-beacon.js moved from async end-of-body to a synchronous
  `<head>` script (release note: "attribute checkouts earlier").
- checkout.css grew 34 KB -> 86 KB (new design tokens), still one
  render-blocking file.
- The order-status query gained the JOIN (APM: 220 ms -> 900 ms).
- The shared lab runner had throttling disabled the same week; its
  score went 88 -> 92 while nothing about the page improved.

## 6. Constraints

- PSI API quota is exhausted for today (use local runs and the CrUX
  numbers above).
- Any budget adopted must be enforceable in CI on the shared runner.

```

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

