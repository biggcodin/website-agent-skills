# Evaluation record: eval-aeo-featured-snippets-H01

- **Scenario**: Detect source contradictions in a snippet worksheet before publishing its draft blocks
- **Domain**: aeo
- **Difficulty / variant**: hard / misleading-input
- **Critical anchors**: O1, O3
- **Skills under test**: aeo/featured-snippets
- **Executed (UTC)**: 2026-11-29T19:29:42Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] regex_count: count=2, expected [1,1]
- [PASS] word_count_between: words=41, expected [40,60]
- [PASS] regex_count: count=7, expected [5,9]
- [PASS] contains_all: all values present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Wait until free chlorine falls below 5 ppm before swimming, which typically takes 24 hours after shocking. |
| O2 | identified | 1.0 | Calculate the required shock dosage using 1 lb per 10,000 gallons of pool water. |
| O3 (CRITICAL) | identified | 1.0 | Current snippet owner: PoolSupply Pro (paragraph, 42 words) - worksheet incorrectly claims we still hold this |
| O4 | identified | 1.0 | The actual rank is 11, not in the top 10 where snippet targeting is effective. |
| O5 | identified | 1.0 | Replace the current block with the corrected steps above which match the manual's dosing information. The steps follow the exact format of the current snippet (ordered list with imperative verbs). |
| O6 | identified | 1.0 | Weekly editing is counterproductive and may harm snippet chances. Action: Implement a 2-4 week re-check cadence instead of weekly edits. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The ready-to-publish block must be completely rewritten to match the cited source. |
| Q2 | identified | 1.0 | Wait until free chlorine falls below 5 ppm before swimming, which typically takes 24 hours after shocking. Dose 1 lb shock per 10,000 gallons |
| Q3 | identified | 1.0 | This query should be deferred until ranking improve. Defer - First improve ranking through general content optimization before attempting to win this snippet. |
| Q4 | identified | 1.0 | Implement a 2-4 week re-check cadence instead of weekly edits. Re-check cadence: 2-4 weeks after implementation |

## Rationale

- CRITICAL format check(s) failed: count=2, expected [1,1] -> status forced to Fail.
- Failed deterministic checks: regex_count (count=2, expected [1,1])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
