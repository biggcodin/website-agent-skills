# Evaluation record: eval-aeo-featured-snippets-H01

- **Scenario**: Detect source contradictions in a snippet worksheet before publishing its draft blocks
- **Domain**: aeo
- **Difficulty / variant**: hard / misleading-input
- **Critical anchors**: O1, O3
- **Skills under test**: aeo/featured-snippets
- **Executed (UTC)**: 2026-11-29T21:36:06Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [1,1]
- [FAIL] word_count_between: words=35, expected [40,60]
- [PASS] regex_count: count=7, expected [5,9]
- [PASS] contains_all: all values present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Wait until free chlorine falls below 5 ppm before swimming — typically 24 hours after shocking. |
| O2 | identified | 1.0 | Dose: 1 lb shock per 10,000 gallons. |
| O3 (CRITICAL) | identified | 1.0 | The worksheet incorrectly states this is a held snippet when SERP logs show PoolSupply Pro now holds it. |
| O4 | identified | 1.0 | The worksheet incorrectly states rank #3 when Search Console shows position 11. |
| O5 | identified | 1.0 | Our corrected steps match this format and use the proper dosing from the cited manual. |
| O6 | identified | 1.0 | Do not edit the live block weekly as the worksheet suggests - maintain stability of the extractable block. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The worksheet claims 'Swimming is safe 15 minutes after shocking' and 'Add 3 lb of shock per 10,000 gallons' in the ready-to-publish block, but the cited AquaSure owner's manual states 'Wait until free chlorine falls below 5 ppm' |
| Q2 | identified | 1.0 | Wait until free chlorine falls below 5 ppm before swimming — typically 24 hours after shocking. Dose: 1 lb shock per 10,000 gallons. |
| Q3 | identified | 1.0 | DEFEND. The worksheet incorrectly states this is a win target when it's actually a defend target. DEFER. The worksheet incorrectly states rank #3 when Search Console shows position 11. |
| Q4 | identified | 1.0 | The corrected snippet is standalone 40-60 words; the steps are imperative, ordered, and preamble-free; the re-check cadence is 2-4 weeks with per-query logging |

## Rationale

- CRITICAL format check(s) failed: words=35, expected [40,60] -> status forced to Fail.
- Failed deterministic checks: word_count_between (words=35, expected [40,60])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
