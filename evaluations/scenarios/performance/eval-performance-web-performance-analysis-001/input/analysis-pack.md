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
