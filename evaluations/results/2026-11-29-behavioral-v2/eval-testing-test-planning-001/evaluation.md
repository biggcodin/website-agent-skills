# Evaluation record: eval-testing-test-planning-001

- **Scenario**: Risk-based test plan for the self-serve plan upgrade feature with proration decision table
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: testing/test-planning
- **Executed (UTC)**: 2026-11-29T19:41:06Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.89 = 0.6*anchor 0.92 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] regex_count: count=0, expected [12,1000000000]
- [PASS] contains_all: all values present
- [PASS] regex_count: count=42, expected [4,1000000000]
- [PASS] word_count_between: words=1099, expected [400,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | All subscription state transitions in scope (7 transitions) |
| O2 (CRITICAL) | identified | 1.0 | TC2.4 | Source active monthly, upgrade on day 27 of cycle | Credit issued: (3/30) × source monthly price |
| O3 (CRITICAL) | identified | 1.0 | TC3.3 | Seat count = 0 | Rejected with error `seats_out_of_range` |
| O4 | identified | 1.0 | Downgrade flow - Planned for release 3.1 to maintain focused scope for this 6-day window |
| O5 | identified | 1.0 | All planned test cases (TC1.1-TC4.7) have been executed |
| O6 | partial | 0.5 | Total: 7.0 days | Exceeds 6-day window |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | TC2.4 | Source active monthly, upgrade on day 27 of cycle | Credit issued: (3/30) × source monthly price |
| Q2 | partial | 0.5 | R2 - Proration and promo rules | 3 | 3 | 9 | ✓ | |
| Q3 | identified | 1.0 | | ID | Requirement | Input / condition | Expected result | |
| Q4 | identified | 1.0 | Downgrade flow - Planned for release 3.1 to maintain focused scope for this 6-day window |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [12,1000000000])
- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
