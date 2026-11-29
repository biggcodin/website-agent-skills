# Core Web Vitals Thresholds

Shared reference for performance skills. Source of truth:
https://web.dev/articles/vitals — verify current values there.

## Field-data thresholds (75th percentile of real users)

| Metric | Good | Needs improvement | Poor | What it measures |
|--------|------|-------------------|------|------------------|
| LCP | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s | Largest contentful element render time |
| INP | ≤ 200 ms | ≤ 500 ms | > 500 ms | Worst-ish interaction latency (replaced FID, March 2024) |
| CLS | ≤ 0.1 | ≤ 0.25 | > 0.25 | Layout shift score |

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
