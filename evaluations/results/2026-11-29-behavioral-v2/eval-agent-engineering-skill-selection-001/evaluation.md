# Evaluation record: eval-agent-engineering-skill-selection-001

- **Scenario**: Route a "did our prompt tweak regress the agent?" request when the stakeholder demands the wrong skill
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/skill-selection
- **Executed (UTC)**: 2026-11-29T19:54:08Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=7, expected [3,15]
- [PASS] contains_all: all values present
- [PASS] regex_count: count=3, expected [1,10]
- [PASS] regex_count: count=10, expected [3,30]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Primary: agent-evaluation; the primary's "when not to use" checked: "One-off tasks with no repetition" - This is not a one-off task |
| O2 (CRITICAL) | identified | 1.0 | Priya's request for prompt-engineering as primary is a mis-fit because prompt-engineering writes and repairs prompts but cannot measure whether a change regressed performance. |
| O3 | identified | 1.0 | Auxiliary: prompt-engineering (for prompt repair after evidence-based findings, loaded lazily); prompt-engineering explicitly states in its "when not to use" section |
| O4 | identified | 1.0 | not testing/debugging-methodology: Issue is with agent behavior, not code functionality; not code-quality/code-review: Artifacts are prompt outputs and routing decisions, not code |
| O5 | partial | 0.5 | Step 3: Score runs against the rubric using saved traces - Produces quantitative performance comparison showing before/after behavior differences |
| O6 | identified | 1.0 | No auxiliary overrides the primary's ordering - prompt-engineering will only be activated after agent-evaluation completes its analysis |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Domain: Agent performance evaluation, specifically invoice-classification agent behavior; Actions: Evaluate, measure, compare, analyze, fix (prompt only) |
| Q2 | identified | 1.0 | Matching is per-candidate and per-criterion with Verdict column showing pass/fail based on domain/action/scope matches |
| Q3 | identified | 1.0 | not prompt-engineering: Cannot measure whether a prompt change regressed behavior; not error-recovery: No active task failure requiring recovery |
| Q4 | identified | 1.0 | Step 1: Define success criteria and freeze evaluation metrics; Step 2: Build golden task set from the 40 runs (20 before/after tweak); Step 3: Score runs against the rubric using saved traces |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
