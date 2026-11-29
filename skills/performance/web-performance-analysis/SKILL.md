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
