# Field + lab report — Product listing page "Summer Sale" (m.example.com/sale)

Sources: CrUX 28-day p75 (phone, 2026-11-22 refresh) and local Lighthouse
medians (5 runs, mobile throttling) with web-vitals attribution build.
All numbers below are as captured; nothing has been rounded upward.

## 1. Field data (CrUX p75, n = 128,400)

| Metric | p75    |
|--------|--------|
| LCP    | 4.1 s  |
| INP    | 240 ms |
| CLS    | 0.12   |
| TTFB   | 0.42 s |

## 2. LCP (lab, median of 5 runs: 3.9 s)

LCP element: `<img src="/img/promo-hero.avif" alt="Summer sale banner">`
injected into `.promo-slot` by promo.js after it fetches
`/api/promo-config` (client-side injection; the server HTML contains only
the empty slot, so there is no preload hint possible today).

LCP phase breakdown (web-vitals attribution, median):

| Phase        | Time      | What it contains |
|--------------|-----------|------------------|
| TTFB         | 420 ms    | CDN hit on the HTML |
| Load delay   | 1,930 ms  | promo.js download + execute + /api/promo-config round trip before the image URL even exists |
| Load time    | 610 ms    | image bytes (92 KB AVIF) over throttled 4G |
| Render delay | 640 ms    | render-blocking main.css (86 KB) + sync tag-manager.js delay first paint of the slot |

Dominant phase: load delay (1,930 ms) — more than 3x the load time.

## 3. INP (field p75 240 ms; worst lab interaction 280 ms)

Tracked interaction: "Add to cart" click on any listing row.

| Phase              | Time    | What it contains |
|--------------------|---------|------------------|
| Input delay        | 60 ms   | main thread partially busy |
| Processing time    | 180 ms  | applyPromotions() recalculates prices synchronously across all 1,400 listing rows inside the click handler |
| Presentation delay | 40 ms   | style/layout of the updated rows |

Long tasks after load: applyConfig 96 ms (promo config application);
no other tasks over 50 ms. TBT (lab): 310 ms.

## 4. CLS (field p75 0.12; lab 0.11)

Shift sources (DevTools > Experience > Layout Shifts, all
hadRecentInput = false):

| Source | Contribution | Behavior |
|--------|--------------|----------|
| `#promo-strip` iframe injected above the product grid | 0.07 | injected 1.2 s after LCP with no reserved height; pushes the entire grid down |
| Heading font swap ("Playfair Display" vs fallback) | 0.04 | fallback metrics differ; no size-adjust override |
| Product grid images before dimensions applied | 0.01 | brief 1-row jump |

## 5. Notes

- No vitals endpoint exists yet; nothing reports LCP/INP/CLS from real
  users beyond CrUX aggregates.
- The team has been recompressing the hero AVIF for two sprints; load
  time barely moved (640 ms -> 610 ms) and field LCP did not move.
