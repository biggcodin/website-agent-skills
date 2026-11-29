# Evaluation record: eval-code-quality-refactoring-H01

- **Scenario**: Pre-freeze cleanup of a hot pricing engine where the "safe" rename breaks external SDK consumers
- **Domain**: code-quality
- **Difficulty / variant**: hard / edge-case
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/refactoring
- **Executed (UTC)**: 2026-11-29T20:02:18Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: NOT safe
- [PASS] regex_count: count=3, expected [3,40]
- [PASS] regex: Expand-contract
- [PASS] regex_count: count=13, expected [1,25]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The rename from `compute_quote` to `calculate_quote` is NOT safe before the freeze. Evidence: `downstream-consumers.md` confirms that `billing-export` (external repo) imports `compute_quote` directly from our SDK's `__all__` surface. |
| O2 (CRITICAL) | identified | 1.0 | The rounding fix (truncation → half-up rounding) is a behavior change that must not be mixed into the refactor. Evidence: `downstream-consumers.md` shows `billing-export` relies on the current truncation behavior for penny reconciliation against the general ledger. |
| O3 | identified | 1.0 | def test_truncation_bug_compatible():"""Current code truncates cents (bug-compatible: pinned intentionally)""" |
| O4 | identified | 1.0 | Explicitly deferred past freeze: 1. Rename compute_quote to calculate_quote... 2. Fix truncation → half-up rounding |
| O5 | identified | 1.0 | Pre-freeze sequence: 1. Extract tier constants... 2. Extract tier discount calculation... 3. Extract coupon calculation... 4. Extract rebate calculation... 5. Deduplicate discount logic |
| O6 | identified | 1.0 | Deduplicate discount logic - Refactor `apply_loyalty_discount` to use TIER_DISCOUNT_RATES |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The rename from `compute_quote` to `calculate_quote` is NOT safe before the freeze. Evidence: `downstream-consumers.md` confirms that `billing-export` (external repo) imports `compute_quote` directly from our SDK's `__all__` surface. |
| Q2 | partial | 0.5 | def test_truncation_bug_compatible():"""Current code truncates cents (bug-compatible: pinned intentionally)""" |
| Q3 | identified | 1.0 | Pre-freeze sequence: 1. Extract tier constants... 2. Extract tier discount calculation... 3. Extract coupon calculation... 4. Extract rebate calculation... 5. Deduplicate discount logic |
| Q4 | identified | 1.0 | Mechanism: Expand-contract with deprecation window... Steps: a. Add `calculate_quote` as alias to `compute_quote` in module... e. Remove `compute_quote` after deprecation period |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
