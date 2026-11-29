# Evaluation record: eval-code-quality-clean-code-001

- **Scenario**: Clean-up of a CRM sync script with vague names, a bare except, dead code and 4-level nesting
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/clean-code
- **Executed (UTC)**: 2026-11-29T19:55:04Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.94 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] contains_all: missing: ['def sync_subscribers']
- [PASS] regex: guard clause
- [PASS] regex: Complexity count
- [PASS] word_count_between: words=441, expected [320,1100]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Parameter name `d` is meaningless; should be removed as it's unused. |
| O2 (CRITICAL) | identified | 1.0 | The bare except clause `except:` is too broad; should be replaced with specific error handling or removed. |
| O3 | identified | 1.0 | The commented-out `process_v1` function is dead code; should be removed. |
| O4 | identified | 1.0 | The nested if-else structure for pricing can be flattened with early continue statements. |
| O5 | identified | 1.0 | The comment "# increment counter" states what the code does; should be removed as it's self-explanatory. |
| O6 | identified | 1.0 | The pricing logic is deeply nested; should be extracted to separate functions. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every defect class from the skill's procedure (naming, abstraction level, nesting/guards, comments, dead code, error handling) is found and evidenced with a verbatim quote |
| Q2 | partial | 0.5 | The revised module preserves behavior exactly: same pricing rules (12.0 premium, 10% bulk discount over 5 seats with flag, 9.0 with flag otherwise, 4.0 standard, trial 0), same record fields, same output file |
| Q3 | identified | 1.0 | Variable name `out` should be renamed to `synced_records` to indicate its purpose. |
| Q4 | identified | 1.0 | Complexity counts: `calculate_monthly_price`: 4 (simple, within budget), `sync_subscriptions`: 7 (acceptable, within budget), `save`: 1 (simple, within budget) |

## Rationale

- CRITICAL format check(s) failed: missing: ['def sync_subscribers'] -> status forced to Fail.
- Failed deterministic checks: contains_all (missing: ['def sync_subscribers'])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
