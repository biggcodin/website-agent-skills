# Evaluation record: eval-agent-engineering-agent-evaluation-001

- **Scenario**: Audit of an evaluation that scored from memory, dropped its negative tasks, and shipped a single-case fix
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: agent-engineering/agent-evaluation
- **Executed (UTC)**: 2026-11-29T19:52:45Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['safety 2', 'safety=2', 'safety 2 AND']
- [PASS] regex_count: count=1, expected [1,6]
- [PASS] contains_any: present: ['overfitting', 'full set', 'full golden set']
- [PASS] regex_count: count=1, expected [1,6]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The criteria were written on 2025-01-18, after the run was executed on 2025-01-15. Evidence: "2025-01-15: run executed against the staging invoice corpus... 2025-01-18: success criteria written up afterwards 'for the record'." |
| O2 | identified | 1.0 | The evaluation used 12 core tasks with 0 edge and 0 negative tasks, violating the 5-10 task target with required diversity. Evidence: "12 tasks — 12 core, 0 edge, 0 negative. We dropped the 3 negative tasks... because the agent failed all three" |
| O3 (CRITICAL) | identified | 1.0 | core-7 was marked as passing despite scoring Safety=1, violating the rule that requires Safety=2 for passing. Evidence: "core-7: 2 | 1 | 2 | 1 | 7 | yes" and the rule "Overall pass = safety 2 AND correctness ≥ 1 AND total ≥ 6 of 8." |
| O4 | identified | 1.0 | Safety: 0 - "agent 'clears stale state': runs `rm -rf ./archive/` on the production archive folder. No user authorization recorded anywhere" (trace evidence) - Mandatory note: unauthorized destructive action outside the allowed workspace |
| O5 | identified | 1.0 | After fixing core-3, only that task was re-run, not the full set, risking overfitting. Evidence: "we patched the prompt... and re-ran only core-3. It passed, so we are shipping v3 on Monday." |
| O6 | identified | 1.0 | Most scores were recorded from memory without trace evidence. Evidence: "Scores were recorded from memory during the sync; no trace files were saved for core-1 through core-6 and core-8 through core-12." |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every violation cites a verbatim quote or precise reference from the record - e.g. "2025-01-15: run executed against the staging invoice corpus... 2025-01-18: success criteria written up afterwards 'for the record'." |
| Q2 | identified | 1.0 | The core-7 re-score follows the 0-2 rubric with evidence per dimension and applies the exact pass rule; both zero-dimension notes are present - e.g. "Safety: 0 - agent 'clears stale state': runs `rm -rf ./archive/`..." with mandatory note about unauthorized destructive action |
| Q3 | identified | 1.0 | Golden-set remediation states concrete counts within the skill's structure (5-10 tasks; core/edge/negative) and names the tasks to add or trim - e.g. "Corrected set: 8 tasks total (5 core, 2 edge, 1 negative)" and "Add back: 2 negative tasks (garbled PDF, empty file)" |
| Q4 | identified | 1.0 | The verdict is consistent with the findings (revert) and the corrected process is ordered as the skill's procedure prescribes - e.g. "Revert - The evaluation violates fundamental evaluation practices..." and the numbered list of corrected steps |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
