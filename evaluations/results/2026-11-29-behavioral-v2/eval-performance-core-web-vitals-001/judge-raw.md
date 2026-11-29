# Judge response (verbatim, unedited)

```json
{
  "anchors": [
    {
      "id": "O1",
      "verdict": "partial",
      "evidence": "Preload the promo image by adding <link rel=\"preload\" as=\"image\" href=\"/img/promo-hero.avif\" fetchpriority=\"high\">"
    },
    {
      "id": "O2",
      "verdict": "identified",
      "evidence": "Virtualize the listing grid to limit the number of rows processed during applyPromotions()"
    },
    {
      "id": "O3",
      "verdict": "identified",
      "evidence": "Reserve space with a fixed height or aspect-ratio on the iframe container before content is loaded"
    },
    {
      "id": "O4",
      "verdict": "identified",
      "evidence": "Add size-adjust metrics to the Playfair Display font CSS to match fallback metrics"
    },
    {
      "id": "O5",
      "verdict": "identified",
      "evidence": "LCP 4.1 s = Poor (>4.0 s), CLS 0.12 = Needs improvement (>0.1), INP 240 ms = Needs improvement (>200 ms)"
    },
    {
      "id": "O6",
      "verdict": "partial",
      "evidence": "import { onLCP, onINP, onCLS } from 'web-vitals'; const send = (m) => navigator.sendBeacon('/vitals', JSON.stringify(m));"
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "identified",
      "evidence": "LCP 4.1 s, INP 240 ms, CLS 0.12, TTFB 0.42 s, Load delay 1,930 ms, Processing 180 ms"
    },
    {
      "id": "Q2",
      "verdict": "identified",
      "evidence": "Dominant phase: Load delay (1,930 ms) Fix: Preload the promo image... Dominant phase: Processing (180 ms) Fix: Virtualize the listing grid"
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "## Metric classification ## LCP diagnosis ## INP diagnosis ## CLS attribution ## Monitoring plan"
    },
    {
      "id": "Q4",
      "verdict": "missed",
      "evidence": "no corresponding passage found"
    }
  ],
  "notes": "Candidate missed evidence against image compression but correctly identified dominant phases and sources."
}
```
