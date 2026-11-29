# Evaluation record: eval-agent-engineering-prompt-engineering-001

- **Scenario**: Repair a triage prompt with a contradiction, vague qualifiers, and examples that break their own output contract
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/prompt-engineering
- **Executed (UTC)**: 2026-11-29T19:53:42Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] word_count_between: words=460, expected [60,400]
- [PASS] contains_all: all values present
- [PASS] regex_count: count=10, expected [7,40]
- [PASS] regex: P1

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | On conflict between layers, the higher layer wins; if you must deviate from a lower layer, explain in the output. |
| O2 (CRITICAL) | identified | 1.0 | Filler-ban rule: If a field has no content, write `null` — never invent content, never omit the key. |
| O3 | identified | 1.0 | Priority is "high" if: (a) involves duplicate charges, (b) refund delay > 7 days, (c) currency mismatch affecting payment, or (d) legal/data breach concern |
| O4 | identified | 1.0 | Cite evidence from ticket text for every classification claim |
| O5 | identified | 1.0 | Output:
category: billing-duplicate
priority: high
root_cause: duplicate charge on renewal
next_action: process refund for duplicate charge |
| O6 | identified | 1.0 | Example 1 (typical)
Example 2 (boundary - high word count)
Example 3 (trap - looks like low priority but is high) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Output must be a YAML object with exactly these keys in order: category, priority, root_cause, and next_action |
| Q2 | identified | 1.0 | Filler-ban rule: If a field has no content, write `null` — never invent content, never omit the key. |
| Q3 | identified | 1.0 | Defect | Verbatim evidence | Technique applied
--------|-------------------|------------------- |
| Q4 | identified | 1.0 | Test inputs: 1. Typical case 2. Boundary case 3. Trap case |

## Rationale

- Failed deterministic checks: word_count_between (words=460, expected [60,400])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
