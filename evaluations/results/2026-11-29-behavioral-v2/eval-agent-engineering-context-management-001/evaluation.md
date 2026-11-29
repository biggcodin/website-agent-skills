# Evaluation record: eval-agent-engineering-context-management-001

- **Scenario**: Context audit of a migration trace that re-reads a 12k-token file four times and pastes a 400-line transcript to a sub-agent
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/context-management
- **Executed (UTC)**: 2026-11-29T19:53:15Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [1,12]
- [PASS] regex_count: count=1, expected [1,3]
- [PASS] regex_count: count=1, expected [1,20]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Step 3: read pricing-catalog.md (12,400 tokens, full file) - violates progressive loading rule. |
| O2 (CRITICAL) | identified | 1.0 | Step 17 (user): 'Actually the deadline moved to March 14.' — acknowledged in chat; not written anywhere |
| O3 | identified | 1.0 | Step 11: tool returns validation log (1,020 lines). Agent: 'attaching the full log to context for reference.' |
| O4 | identified | 1.0 | Step 24: handoff to cleanup sub-agent — message: 'Here is everything so far: [full transcript pasted, 400 lines]' |
| O5 | identified | 1.0 | Step 28: agent sets export headers using schema_version: v1 (recalled from step 2) — does not re-read export-config.yaml |
| O6 | identified | 1.0 | No checkpoint summaries were written at any point - violates scheduled checkpoints rule. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | 1. **Front-loading irrelevant data**: 'Step 3: read pricing-catalog.md (12,400 tokens, full file)' - violates progressive loading rule. |
| Q2 | identified | 1.0 | Constraints (verbatim): 'do not touch pricing-legacy.csv — it feeds the legacy reports'; 'Deadline is March 14' |
| Q3 | identified | 1.0 | For pricing-catalog.md: search first to locate needed sections, then read only with offset/limit for the specific range needed. |
| Q4 | partial | 0.5 | This is a large task (30 steps, multi-phase with handoff to sub-agent). The skill prescribes: checkpoints after every phase (after step 23), state file from the start, and cadence of checkpointing every ~15 calls. |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
