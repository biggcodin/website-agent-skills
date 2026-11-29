# Evaluation record: eval-code-quality-code-review-001

- **Scenario**: Review of a 920-line bulk-refund PR with SQL interpolation, an off-by-one loop and no tests
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/code-review
- **Executed (UTC)**: 2026-11-29T20:01:01Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.66 = 0.6*anchor 0.58 + 0.2*format 0.80 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['request-changes']
- [PASS] regex_count: count=9, expected [4,25]
- [FAIL] contains_all: missing: ['UPDATE refunds', 'range(len(refund_ids) - 1)']
- [PASS] word_count_between: words=303, expected [260,950]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | SQL injection vulnerability in dynamic query construction — use parameterized queries instead of string formatting for status and id. |
| O2 (CRITICAL) | partial | 0.5 | Loop excludes last element in refund_ids list (range goes to len-1) — change to include all items. |
| O3 | identified | 1.0 | No authentication beyond login_required — verify user has permission to perform bulk refunds. |
| O4 | identified | 1.0 | No tests present for the new bulk refund functionality. The existing refund test suite passes but does not cover the new bulk refund functionality. |
| O5 | missed | 0.0 | no corresponding passage found |
| O6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Blocker — payments/refunds.py:14-22 — SQL injection vulnerability in dynamic query construction — use parameterized queries instead of string formatting for status and id. |
| Q2 | partial | 0.5 | Blocker — payments/refunds.py:23-25 — Missing transaction isolation — concurrent bulk refunds could cause race conditions with partial refund amount recalculation — wrap in database transaction. |
| Q3 | identified | 1.0 | Blocker — payments/refunds.py:14-22 — SQL injection vulnerability in dynamic query construction — use parameterized queries instead of string formatting for status and id. |
| Q4 | identified | 1.0 | The existing refund test suite passes but does not cover the new bulk refund functionality. The refund.partial branch logic is untested, which is concerning given the amount recalculation logic. |

## Rationale

- CRITICAL format check(s) failed: missing: ['UPDATE refunds', 'range(len(refund_ids) - 1)'] -> status forced to Fail.
- Failed deterministic checks: contains_all (missing: ['UPDATE refunds', 'range(len(refund_ids) - 1)'])
- Anchors missed entirely: O5, O6.
- Anchors only partially addressed: O2.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
