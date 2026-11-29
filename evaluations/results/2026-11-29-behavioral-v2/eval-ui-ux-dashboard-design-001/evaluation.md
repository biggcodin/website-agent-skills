# Evaluation record: eval-ui-ux-dashboard-design-001

- **Scenario**: Fix a 16-widget L0 dashboard proposal full of vanity tiles, chart anti-patterns, and no decision question
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: ui-ux/dashboard-design
- **Executed (UTC)**: 2026-11-29T20:32:34Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [FAIL] regex_count: count=0, expected [1,20]
- [PASS] regex_count: count=4, expected [3,60]
- [PASS] word_count_between: words=241, expected [80,500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Which campaigns do I scale or kill this week? Every widget on this dashboard must directly help answer this question. |
| O2 (CRITICAL) | identified | 1.0 | Active users right now | No — decision doesn't change | No | No | 0/3 | Cut |
| O3 | identified | 1.0 | Current CPA + delta vs last week + sparkline (7 days) Current ROAS + delta vs last week + sparkline (7 days) |
| O4 | identified | 1.0 | W6: Sessions by channel | Pie chart with 9 slices | Comparison across categories | Horizontal bar (sort by value, y-axis starts at 0) |
| O5 | identified | 1.0 | Top band (KPI tiles - F-pattern layout): 1. CPA by campaign (largest tile, top-left) ... Detail band: Table with campaign-level CPA, ROAS, and CTR |
| O6 | identified | 1.0 | Refresh Cadence: CPA, ROAS, CTR: Daily (matches decision cadence) Spend by channel: Hourly (matches platform capability) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | CPA by campaign | Yes — pause/scale | Yes (lower better) | Yes (performance lead) | 3/3 | Primary KPI |
| Q2 | identified | 1.0 | Top band (KPI tiles - F-pattern layout): 1. CPA by campaign (largest tile, top-left) ... 2. ROAS (second largest, top-right) |
| Q3 | identified | 1.0 | W6: Sessions by channel | Pie chart with 9 slices | Comparison across categories | Horizontal bar (sort by value, y-axis starts at 0) |
| Q4 | identified | 1.0 | Campaign detail view: Shows CPA, ROAS, CTR trends for individual campaigns with drill-down from top band KPIs |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [1,20])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
