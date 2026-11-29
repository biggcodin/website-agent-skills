# Evaluation record: eval-performance-web-performance-analysis-001

- **Scenario**: Field-first bottleneck localization for a slow confirmation page with a misleading Lighthouse score
- **Domain**: performance
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O5
- **Skills under test**: performance/web-performance-analysis
- **Executed (UTC)**: 2026-11-29T20:20:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.92 = 0.6*anchor 1.00 + 0.2*format 0.60 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: median
- [FAIL] contains_any: none present
- [PASS] regex_count: count=5, expected [5,7]
- [FAIL] word_count_between: words=182, expected [30,180]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The 92-score lab run is unreliable because: 1. It was run with throttling disabled (runner config uses --throttling-method=provided) |
| O2 | identified | 1.0 | TTFB > 800 ms: Field p75 is 1.3s, lab measures 1.21s, both significantly exceeding the 800ms threshold |
| O3 | identified | 1.0 | Synchronous script in head: The analytics-beacon.js moved from async end-of-body to synchronous in-head position, causing a ~210ms main-thread block |
| O4 | identified | 1.0 | budgets": [{ "path": "/checkout/confirmation/*", "resourceSizes": [{ "resourceType": "script", "budget": 170 |
| O5 (CRITICAL) | identified | 1.0 | The 88 → 92 score movement must not be used as evidence because: 1. The lab runner configuration changed (throttling disabled) |
| O6 | identified | 1.0 | Server-side TTFB increase: From 0.9s to 1.3s p75 (400ms increase) due to: - The order-status DB query gaining a JOIN |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | LCP 4.6 s poor, INP 310 ms needs improvement, CLS 0.08 good, TTFB 1.3 s poor (> 800 ms) |
| Q2 | identified | 1.0 | 1. Server-side TTFB increase: From 0.9s to 1.3s p75 (400ms increase) 2. Client-side blocking resources 3. LCP discovery delay |
| Q3 | identified | 1.0 | CI enforcement: Add the budget to the project's lighthouse config and run with `--budget-path=./budget.json` |
| Q4 | identified | 1.0 | The 92-score lab run is unreliable because: 1. It was run with throttling disabled 2. It's a single run 3. It's on desktop while field data is from mobile |

## Rationale

- Failed deterministic checks: contains_any (none present); word_count_between (words=182, expected [30,180])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
