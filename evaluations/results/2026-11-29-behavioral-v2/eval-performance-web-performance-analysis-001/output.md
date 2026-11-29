# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:20:32Z_

---

## Field vs lab

| Metric | Field p75 | Lab | Threshold | Verdict | Trusted source | Reason |
|--------|-----------|-----|-----------|---------|---------------|--------|
| LCP    | 4.6 s     | 2.9 s | <= 2.5 s | Exceeds | Field | Field p75 (4.6s) is 1.6s over threshold; lab (2.9s) is 0.4s over threshold but contradicts field data |
| INP    | 310 ms    | N/A  | <= 200 ms | Exceeds | Field | Field p75 (310ms) exceeds threshold; lab doesn't measure INP |
| CLS    | 0.08      | N/A  | <= 0.1   | Within   | Field | Field p75 (0.08) is within threshold; lab doesn't measure CLS |
| TTFB   | 1.3 s     | 1.21 s | <= 800 ms | Exceeds | Both | Both field (1.3s) and lab (1.21s) exceed threshold by significant margins |

The 92-score lab run is unreliable because:
1. It was run with throttling disabled (runner config uses --throttling-method=provided)
2. It's a single run (skill requires 3-5 runs for median)
3. It's on desktop while field data is from mobile devices
4. The runner migration broke comparability with previous runs

## Bottleneck localization

Based on the symptom table, the bottleneck is **Server** with supporting evidence:

1. TTFB > 800 ms: Field p75 is 1.3s, lab measures 1.21s, both significantly exceeding the 800ms threshold
2. Independent server timing confirms TTFB of 1.21s with DNS (0.01s) and TLS (0.09s) being quick, so the delay is server-side
3. APM shows order-status DB query averages 900ms (was 220ms before release), indicating a server-side performance regression
4. Page-cache hit rate is only 4% (96% misses), suggesting caching issues

First probes:
1. Check server logs for slow queries during the DB JOIN operation
2. Verify why the confirmation route is not in the page-cache allowlist
3. Examine the server-side code for the newly added JOIN in the order-status query

## Waterfall and priority findings

1. **Render-blocking CSS growth**: The checkout.css file grew from 34KB to 86KB and is still render-blocking, causing a 1,220ms delay before CSS can be processed.

2. **Synchronous script in head**: The analytics-beacon.js moved from async end-of-body to synchronous in-head position, causing a ~210ms main-thread block before first paint.

3. **Low-priority LCP resource**: The confirmation-hero.png (LCP element) has a Low priority and is only discovered after CSSOM is built at 1,430ms.

4. **Serial dependency chain**: The font resource (/fonts/checkout-bold.woff2) waits on the CSS file, creating a serial chain that delays LCP candidate discovery.

5. **JS execution order**: The confirmation.js (1,505ms) executes before LCP and has Medium priority, potentially delaying LCP.

## Performance budget

```json
{
  "budgets": [
    {
      "path": "/checkout/confirmation/*",
      "resourceSizes": [
        {
          "resourceType": "script",
          "budget": 170
        },
        {
          "resourceType": "stylesheet",
          "budget": 86
        }
      ],
      "timings": [
        {
          "metric": "largest-contentful-paint",
          "budget": 2500
        },
        {
          "metric": "time-to-first-byte",
          "budget": 800
        }
      ]
    }
  ]
}
```

CI enforcement: Add the budget to the project's lighthouse config and run with `--budget-path=./budget.json`. Configure CI to fail if Lighthouse audits exceed the defined budgets. For the checkout confirmation route specifically, add a post-deploy verification that runs Lighthouse with mobile throttling and compares against the archived previous release.

## Regression analysis

The 3.9s → 4.6s p75 LCP drop between releases is attributed to:

1. **Server-side TTFB increase**: From 0.9s to 1.3s p75 (400ms increase) due to:
   - The order-status DB query gaining a JOIN, increasing from 220ms to 900ms average
   - Page-cache hit rate dropping to 4% (96% misses)

2. **Client-side blocking resources**: 
   - checkout.css growing from 34KB to 86KB (52KB increase)
   - analytics-beacon.js moved from async to synchronous execution

3. **LCP discovery delay**: 
   - confirmation-hero.png has Low priority and is discovered late (1,430ms)
   - Serial dependency chain between CSS and font resources

The 88 → 92 score movement must not be used as evidence because:
1. The lab runner configuration changed (throttling disabled)
2. Single run instead of required 3-5 runs for median
3. Desktop emulation instead of mobile field data
4. No INP measurement in lab despite field INP regression (280ms → 310ms)
5. The score improvement masks actual metric regressions
