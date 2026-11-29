# Evaluation record: eval-code-quality-code-review-001

- **Scenario**: Review of a 920-line bulk-refund PR with SQL interpolation, an off-by-one loop and no tests
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/code-review
- **Executed (UTC)**: 2026-11-29T21:32:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.73 = 0.6*anchor 0.58 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['request-changes', 'request changes']
- [PASS] regex_count: count=9, expected [4,25]
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=298, expected [260,950]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Blocker — payments/refunds.py:15 — SQL injection vulnerability — Use parameterized queries instead of string formatting in cursor.execute("UPDATE refunds SET status = '{status}' WHERE id = {rid}") |
| O2 (CRITICAL) | identified | 1.0 | Blocker — payments/refunds.py:13 — Potential data loss due to incorrect loop range — Change range(len(refund_ids) - 1) to range(len(refund_ids)) to process all refund IDs in the list |
| O3 | missed | 0.0 | no corresponding passage found |
| O4 | identified | 1.0 | Tests missing for the new behavior. PR description states "No new tests needed — the existing refund suite passes," but this doesn't cover the new bulk refund functionality or the refund.partial branch. |
| O5 | partial | 0.5 | Minor — payments/refunds.py:12 — Unused variable — Remove the unused 'tmp' variable assigned at line 12 |
| O6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Blocker — payments/refunds.py:15 — SQL injection vulnerability — Use parameterized queries instead of string formatting in cursor.execute("UPDATE refunds SET status = '{status}' WHERE id = {rid}") |
| Q2 | identified | 1.0 | Blocker — payments/refunds.py:13 — Potential data loss due to incorrect loop range — Change range(len(refund_ids) - 1) to range(len(refund_ids)) to process all refund IDs in the list |
| Q3 | partial | 0.5 | Blocker — payments/refunds.py:15 — SQL injection vulnerability — Use parameterized queries instead of string formatting in cursor.execute("UPDATE refunds SET status = '{status}' WHERE id = {rid}") |
| Q4 | identified | 1.0 | Split the 920-line diff to comply with the ~400-line review limit per pass |

## Rationale

- Anchors missed entirely: O3, O6.
- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
