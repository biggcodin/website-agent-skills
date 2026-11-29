# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:14:21Z_

---

## Metric classification

| Metric | Field p75 | Threshold band |
|--------|-----------|----------------|
| LCP    | 4.1 s     | Poor (>4.0 s)  |
| INP    | 240 ms    | Needs improvement (>200 ms) |
| CLS    | 0.12      | Needs improvement (>0.1) |
| TTFB   | 0.42 s    | Good (≤800 ms) |

## LCP diagnosis

Element: `<img src="/img/promo-hero.avif" alt="Summer sale banner">` in `.promo-slot`

| Phase        | Time (ms) |
|--------------|-----------|
| TTFB         | 420       |
| Load delay   | 1,930     |
| Load time    | 610       |
| Render delay | 640       |

Dominant phase: Load delay (1,930 ms)

Fix: Preload the promo image by adding `<link rel="preload" as="image" href="/img/promo-hero.avif" fetchpriority="high">` to the HTML head, and move the promo injection logic to server-side rendering or preload the promo configuration to eliminate the round trip delay.

## INP diagnosis

Tracked interaction: "Add to cart" click on any listing row

| Phase         | Time (ms) |
|---------------|-----------|
| Input delay   | 60        |
| Processing    | 180       |
| Presentation  | 40        |

Dominant phase: Processing (180 ms)

Fix: Virtualize the listing grid to limit the number of rows processed during applyPromotions(), or move the price recalculation to Web Workers to prevent blocking the main thread during the click handler.

## CLS attribution

| Source | Contribution | Fix |
|--------|--------------|-----|
| `#promo-strip` iframe | 0.07 | Reserve space with a fixed height or aspect-ratio on the iframe container before content is loaded |
| Heading font swap | 0.04 | Add size-adjust metrics to the Playfair Display font CSS to match fallback metrics |
| Product grid images | 0.01 | Set explicit width/height or aspect-ratio on product images before they load |

## Monitoring plan

```javascript
import { onLCP, onINP, onCLS } from 'web-vitals';
const send = (m) => navigator.sendBeacon('/vitals', JSON.stringify(m));
onLCP(send); onINP(send); onCLS(send);
```

Alert on p75 values crossing thresholds:
- LCP > 4.0 s (Poor)
- INP > 200 ms (Needs improvement)
- CLS > 0.1 (Needs improvement)

Route reports to analytics endpoint and set up dashboards to track these metrics over time, with weekly reports on metric trends and alerts for any metric crossing into Poor status.
