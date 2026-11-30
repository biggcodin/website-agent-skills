# Core Web Vitals Thresholds

Shared reference for performance skills. Source of truth:
https://web.dev/articles/vitals — verify current values there.

## Anti-hallucination guard

Never invent CWV facts. There is no "Visual Stability Index" metric, no
"CWV 2.0", and the three thresholds below have been stable since their
introduction — do not "update" them from memory. INP replaced FID as a
Core Web Vital on 2024-03-12; FID was removed from CrUX and PageSpeed
Insights in September 2024. If a task quotes a threshold or metric name
not present on this page, re-verify against the source of truth before
using it, and say so in the deliverable.

## Field-data thresholds (75th percentile of real users)

| Metric | Good | Needs improvement | Poor | What it measures |
|--------|------|-------------------|------|------------------|
| LCP | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s | Largest contentful element render time |
| INP | ≤ 200 ms | ≤ 500 ms | > 500 ms | Worst-ish interaction latency (replaced FID, March 2024) |
| CLS | ≤ 0.1 | ≤ 0.25 | > 0.25 | Layout shift score |

Field data is assessed at the 75th percentile, per page AND per origin;
when page-level and origin-level disagree, the page-level signal
describes that page's experience. SPA soft navigations may be excluded
from lab tools — check what the tool actually measured before reporting.

## Noise floor (before acting on p75)

Act on a p75 value only with enough samples: a route with fewer than 50
field samples is statistically noisy — label it "insufficient data"
instead of Good/Poor, and gather RUM or more traffic before committing
engineering time. An origin-level aggregate never justifies a
route-level verdict.

## LCP decomposition (diagnosis, not thresholds)

LCP = TTFB + resource load delay + resource load duration + element
render delay. Optimize the largest component first: TTFB > 800 ms is a
server/CDN problem; a large load delay means the browser discovered the
LCP resource too late (preload, priority hints); long load duration is
delivery size/cache; render delay is main-thread or client-render
blocking. Decompose before recommending — "add a CDN" is not a
diagnosis.

## Lab measurement notes

- Use Lighthouse / PageSpeed Insights for diagnosis, field data (CrUX,
  RUM) for truth. Lab ≠ field: lab uses a constrained device profile.
- Test on slow 4G throttling and a mid-tier CPU profile by default.
- Measure what the user experiences, not what the network delivered.

## Common causes and first fixes

| Metric | Top causes | First fixes |
|--------|-----------|-------------|
| LCP | Late-discovered hero image, slow server TTFB, render-blocking chain | Preload hero, image CDN + right sizes, cache/SSR HTML, critical CSS inline |
| INP | Long main-thread tasks, hydration flood, large DOM | Split tasks, reduce client JS, event handler deferral, virtualize giant lists |
| CLS | Images/ads without reserved space, late fonts, injected banners | width/height or aspect-ratio on media, `font-display: swap` with metric-compatible fallbacks, reserve slots |

## Resource hints quick map

- `preload` — this page certainly needs it soon (hero image, critical font).
- `preconnect` — open early connection to third-party origin (dns+tcp+tls).
- `prefetch` — next navigation likely needs it.
- `modulepreload` — JS module graph for this page.
- Caution: each preload steals bandwidth from something else; audit after use.

## Measurement commands

- Lighthouse CLI: `npx lighthouse <url> --preset=perf --output=json`
- Field data: CrUX via PageSpeed Insights API (needs key) or user's RUM.
