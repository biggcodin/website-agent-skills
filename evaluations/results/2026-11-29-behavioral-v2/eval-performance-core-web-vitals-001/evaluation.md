# Evaluation record: eval-performance-core-web-vitals-001

- **Scenario**: Metric-by-metric CWV diagnosis of a listing page from a p75 field and lab report
- **Domain**: performance
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O5
- **Skills under test**: performance/core-web-vitals
- **Executed (UTC)**: 2026-11-29T20:14:21Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.81 = 0.6*anchor 0.83 + 0.2*format 0.80 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: Load delay
- [PASS] regex: 1,930 ms
- [FAIL] contains_all: missing: ['metric-compatible']
- [PASS] regex_count: count=5, expected [5,7]
- [PASS] word_count_between: words=80, expected [40,220]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | partial | 0.5 | Preload the promo image by adding <link rel="preload" as="image" href="/img/promo-hero.avif" fetchpriority="high"> |
| O2 | identified | 1.0 | Virtualize the listing grid to limit the number of rows processed during applyPromotions() |
| O3 | identified | 1.0 | Reserve space with a fixed height or aspect-ratio on the iframe container before content is loaded |
| O4 | identified | 1.0 | Add size-adjust metrics to the Playfair Display font CSS to match fallback metrics |
| O5 (CRITICAL) | identified | 1.0 | LCP 4.1 s = Poor (>4.0 s), CLS 0.12 = Needs improvement (>0.1), INP 240 ms = Needs improvement (>200 ms) |
| O6 | partial | 0.5 | import { onLCP, onINP, onCLS } from 'web-vitals'; const send = (m) => navigator.sendBeacon('/vitals', JSON.stringify(m)); |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | LCP 4.1 s, INP 240 ms, CLS 0.12, TTFB 0.42 s, Load delay 1,930 ms, Processing 180 ms |
| Q2 | identified | 1.0 | Dominant phase: Load delay (1,930 ms) Fix: Preload the promo image... Dominant phase: Processing (180 ms) Fix: Virtualize the listing grid |
| Q3 | identified | 1.0 | ## Metric classification ## LCP diagnosis ## INP diagnosis ## CLS attribution ## Monitoring plan |
| Q4 | missed | 0.0 | no corresponding passage found |

## Rationale

- Failed deterministic checks: contains_all (missing: ['metric-compatible'])
- Anchors only partially addressed: O1, O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
