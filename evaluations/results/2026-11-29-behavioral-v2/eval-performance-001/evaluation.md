# Evaluation record: eval-performance-001

- **Scenario**: Core Web Vitals diagnosis from a realistic page profile
- **Domain**: performance
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: performance/core-web-vitals, performance/web-performance-analysis
- **Executed (UTC)**: 2026-11-29T20:13:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: priority
- [PASS] regex: 2.1MB
- [PASS] regex: code splitt

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| P1 | identified | 1.0 | The hero image is 2.1MB with no optimization (large payload) |
| P2 | identified | 1.0 | Three render-blocking scripts in head (jquery.min.js 90KB, analytics.js 240KB, bundle.js 1.2MB) |
| P3 | identified | 1.0 | Footer ad iframe injected with no reserved height |
| P4 | identified | 1.0 | No `Cache-Control` header for HTML document |
| P5 | identified | 1.0 | Implement image lazy loading for below-fold images |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Threshold judgment: Poor (exceeds 4.0s threshold) / Threshold judgment: Poor (exceeds 0.25 threshold) |
| Q2 | identified | 1.0 | Root causes: The hero image is 2.1MB with no optimization (large payload) / Footer ad iframe injected with no reserved height |
| Q3 | identified | 1.0 | ## Metric diagnosis / ## Remediation plan / ## Verification |
| Q4 | identified | 1.0 | Prioritization is justified by user impact and effort, and no measurements are invented beyond the profile |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
