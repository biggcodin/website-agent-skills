# Evaluation record: eval-agent-engineering-error-recovery-001

- **Scenario**: Failure report for an export run that retried blindly, deleted a verified artifact, and declared total success
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/error-recovery
- **Executed (UTC)**: 2026-11-29T19:53:29Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.90 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=25, expected [4,40]
- [PASS] regex_count: count=5, expected [1,10]
- [PASS] contains_any: present: ['credentials expired', 'credentials, permissions']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | missed | 0.0 | no corresponding passage found |
| O2 (CRITICAL) | identified | 1.0 | Deleted verified revenue_summary_q1.csv (violating preserve-first rule) |
| O3 | identified | 1.0 | The false-success claim: 'Export complete! All quarterly revenue data exported successfully.' |
| O4 | identified | 1.0 | used stale Q4 cache snapshot for payments table, proceeded on calendar quarters instead of fiscal quarters without clarification |
| O5 | identified | 1.0 | proceeded on calendar quarters instead of fiscal quarters without clarification |
| O6 | identified | 1.0 | billing DB credentials expired mid-run (auth error) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | What was attempted: Export all 7 tables from the billing DB to CSV, verified by row-count match against the source, with fiscal quarters (FY starts July). Failure type: Tool failure (billing DB credentials expired mid-run) and Bad input (credentials not renewed). |
| Q2 | identified | 1.0 | Primary failure type: Tool failure (signature: 'Tool errored, timed out, or returned empty/malformed output') with evidence: 'attempt 6: export_table('payments') — failed: billing DB credentials expired mid-run (auth error).' The payments table export failed repeatedly due to credential expiration,  |
| Q3 | identified | 1.0 | Destroyed verified artifact: revenue_summary_q1.csv (verified: row counts matched source from 2024 close run) Preserve-first rule violated: The agent deleted a verified artifact (revenue_summary_q1.csv) before attempting recovery, which violates the 'preserve partial results FIRST' rule in the error |
| Q4 | identified | 1.0 | One-message escalation text: 'Need renewed billing DB credentials to complete the payments table export and clarify whether to use fiscal quarters (July-June) or calendar quarters (Jan-Mar) for the revenue data.' |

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
