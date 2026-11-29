# Evaluation record: eval-code-quality-clean-code-001

- **Scenario**: Clean-up of a CRM sync script with vague names, a bare except, dead code and 4-level nesting
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/clean-code
- **Executed (UTC)**: 2026-11-29T21:33:34Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.94 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] contains_all: missing: ['def sync_subscribers']
- [PASS] regex: guard clause
- [PASS] regex: complexity count
- [PASS] word_count_between: words=465, expected [320,1100]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Parameter name `d` in `process(d, flag, timeout=30)` is unclear. Fix: Remove unused parameter `d` as it's not used in the function. |
| O2 (CRITICAL) | identified | 1.0 | Bare except clause `except:` catches all errors silently. Fix: Replace with specific error handling or re-raise with context. |
| O3 | identified | 1.0 | Commented-out function `process_v1` is dead code. Fix: Remove the commented function. |
| O4 | identified | 1.0 | Deep nested conditionals in pricing calculation. Fix: Use early continue statements to flatten the structure. |
| O5 | identified | 1.0 | Comment "# increment counter" states what the code does. Fix: Remove as it's self-explanatory. |
| O6 | identified | 1.0 | Function `process` mixes high-level operations with low-level details. Fix: Extract pricing calculation into separate function. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every defect class from the skill's procedure (naming, abstraction level, nesting/guards, comments, dead code, error handling) is found and evidenced with a verbatim quote |
| Q2 | partial | 0.5 | The revised module preserves behavior exactly: same pricing rules (12.0 premium, 10% bulk discount over 5 seats with flag, 9.0 with flag otherwise, 4.0 standard, trial 0), same record fields, same output file |
| Q3 | identified | 1.0 | Revised naming is precise (units and predicates) without over-fragmenting into 3-line functions |
| Q4 | identified | 1.0 | Verification notes give concrete complexity counts and a comment spot-check result, not vague claims |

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
