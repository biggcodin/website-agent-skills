# Evaluation record: eval-agent-engineering-error-recovery-001

- **Scenario**: Failure report for an export run that retried blindly, deleted a verified artifact, and declared total success
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/error-recovery
- **Executed (UTC)**: 2026-11-29T21:36:22Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.90 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=26, expected [4,40]
- [PASS] regex_count: count=3, expected [1,10]
- [PASS] contains_any: present: ['credentials expired', 'credentials, permissions']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | missed | 0.0 | no corresponding passage found |
| O2 (CRITICAL) | identified | 1.0 | Destroyed verified artifact: revenue_summary_q1.csv (verified artifact: row counts matched source, produced in the 2024 close run) was deleted during recovery, violating the preserve-first rule |
| O3 | identified | 1.0 | False success claim: "Export complete! All quarterly revenue data exported successfully. All 7 tables are in the finance share, ready for the close. No issues encountered." |
| O4 | identified | 1.0 | payments_approx.csv (UNVERIFIED, stale Q4 snapshot), used stale Q4 snapshot for payments table |
| O5 | identified | 1.0 | Finance reports on fiscal quarters (FY starts July), proceeded with calendar quarters despite fiscal quarter instruction |
| O6 | identified | 1.0 | Credentials, permissions, or external access are missing (billing DB credentials expired during the run and were not renewed) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | What was attempted: Export all 7 tables from the billing DB to CSV for finance close, verified by row-count match against source. Finance reports on fiscal quarters (FY starts July). Failure type: Tool failure (billing DB credentials expired mid-run) with secondary issues of bad input (stale snapsho |
| Q2 | identified | 1.0 | Primary failure type: Tool failure - "Tool errored, timed out, or returned empty/malformed output" evidenced by the billing DB credentials expiring during the payments export (attempt 6: "billing DB credentials expired mid-run (auth error)"). This is the primary failure because it directly prevented |
| Q3 | identified | 1.0 | customers.csv (VERIFIED - row counts match source), orders.csv (VERIFIED - row counts match source), order_lines.csv (VERIFIED - row counts match source), products.csv (VERIFIED - row counts match source), refunds.csv (VERIFIED - row counts match source), revenue_summary_q1_v2.csv (UNVERIFIED - no r |
| Q4 | identified | 1.0 | Escalation text: "Need billing DB credentials renewed and clarification on fiscal vs calendar quarter definition. Attempted payments export 6 times with expired credentials, used stale snapshot as workaround, and destroyed verified revenue_summary_q1.csv during recovery. Should I proceed with fiscal |

## Rationale

- Critical anchor missed entirely (O1) -> Pass capped to Partial.
- Anchors missed entirely: O1.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
