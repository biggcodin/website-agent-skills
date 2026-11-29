# Evaluation record: eval-testing-regression-testing-001

- **Scenario**: Release gate plan for 2.9.0 with an unreproduced hotfix and a full-suite-per-PR proposal
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: testing/regression-testing
- **Executed (UTC)**: 2026-11-29T19:41:01Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=7, expected [4,1000000000]
- [FAIL] regex_count: count=0, expected [3,1000000000]
- [PASS] regex: BUG-904
- [PASS] word_count_between: words=590, expected [350,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | BUG-904 (double charge fix): VIOLATES the rule. The fix was implemented without a reproduction test. |
| O2 (CRITICAL) | identified | 1.0 | Verdict on full-suite-per-PR: Declined. The 8.5h duration exceeds reasonable CI wait times for PRs and conflicts with the 2-hour release window. |
| O3 | identified | 1.0 | pricing-visual suite (T-301...T-315): 9 min (covers affected page, owned by L. Marsh) |
| O4 | identified | 1.0 | payments-core suite (T-101...T-149): 22 min (dependency used by payments) |
| O5 | identified | 1.0 | T-114 and T-207 will be quarantined for 1 sprint (2 weeks) with assigned owners. M. Chen will take ownership of T-114 (payments), A. Okafor will take ownership of T-207 (orders). |
| O6 | identified | 1.0 | orders-core suite (T-201...T-260): 18 min (module ownership, A. Okafor) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Total time for all changes: 16 + 29 + 47 + 25 = 117 minutes (1.95 hours), within the 2-hour window. |
| Q2 | identified | 1.0 | Every checklist item has a binary pass/block status tied to evidence from the input, with explicit references to evidence. |
| Q3 | identified | 1.0 | The output follows the required section order and uses the skill's tier vocabulary (smoke/core/full) and gate checklist items. |
| Q4 | identified | 1.0 | The one-off marketing landing page will remain manual testing only. Criteria: one-off use case, short lifespan, exploratory nature requiring visual judgment. |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [3,1000000000])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
