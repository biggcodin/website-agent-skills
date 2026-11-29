# Evaluation record: eval-performance-001

- **Scenario**: Core Web Vitals diagnosis from a realistic page profile
- **Domain**: performance
- **Skills under test**: performance/core-web-vitals, performance/web-performance-analysis
- **Executed (UTC)**: 2026-11-29T18:17:08Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.85 = 0.6*anchor 0.80 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: priority
- [PASS] regex: 2.1MB
- [PASS] regex: defer

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| P1 | identified | 1.0 | The LCP element is a 2.1MB hero image with no `preload` or `fetchpriority="high"` attribute |
| P2 | identified | 1.0 | Three render-blocking scripts in head (total ~1.53MB) |
| P3 | identified | 1.0 | Ad iframe injected at 1.8s with no reserved height |
| P4 | identified | 1.0 | No `Cache-Control` header on HTML response |
| P5 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Threshold judgment: Poor (>4.0s threshold) |
| Q2 | identified | 1.0 | Root causes are traced to specific evidence in the profile |
| Q3 | identified | 1.0 | Follows required structure with Metric diagnosis / Remediation plan / Verification |
| Q4 | partial | 0.5 | Prioritization is provided but not explicitly justified by user impact and effort |

## Rationale

- Anchors missed entirely: P5.
