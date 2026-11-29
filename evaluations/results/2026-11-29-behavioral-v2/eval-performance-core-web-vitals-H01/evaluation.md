# Evaluation record: eval-performance-core-web-vitals-H01

- **Scenario**: Reconcile a 30 KB hero cap against pixel-perfect 4K photography on the homepage
- **Domain**: performance
- **Difficulty / variant**: hard / conflicting-requirements
- **Critical anchors**: O1, O4
- **Skills under test**: performance/core-web-vitals
- **Executed (UTC)**: 2026-11-29T20:14:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: ## Conflict analysis

- [PASS] contains_all: all values present
- [PASS] regex_count: count=11, expected [4,60]
- [PASS] regex: srcset
- [PASS] word_count_between: words=188, expected [60,350]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The Brand Director requires a full-bleed 3840x2160 (4K) photography with zero visible compression artifacts... The Performance Board requires a hero image payload ≤ 30 KB |
| O2 | identified | 1.0 | A 30 KB image at 3840x2160 would have severe compression artifacts... A pixel-perfect 4K photographic AVIF with zero visible artifacts realistically weighs between 1,200-1,800 KB |
| O3 | partial | 0.5 | The site performs well for the 87% of users on mobile devices |
| O4 (CRITICAL) | identified | 1.0 | Implement the Performance Board's 30 KB hero image requirement to meet the CrUX p75 LCP ≤ 2.5 s gate |
| O5 | identified | 1.0 | loading="eager" fetchpriority="high" |
| O6 | identified | 1.0 | The hero image will not display at full 4K resolution on desktop devices and will show visible compression artifacts |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | This would consume approximately 960-1,440 ms of download time on mid-tier 4G (at ~10 Mbps effective throughput) |
| Q2 | identified | 1.0 | The Brand Director gives up pixel-perfect 4K display with zero artifacts but gains a responsive hero... The Performance Board gives up the ideal of a 4K hero |
| Q3 | identified | 1.0 | ## Conflict analysis

The Brand Director requires... |
| Q4 | identified | 1.0 | The hero will be compressed to exactly 30 KB for all variants using AVIF format |

## Rationale

- Anchors only partially addressed: O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
