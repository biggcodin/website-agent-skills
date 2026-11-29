# Evaluation record: eval-code-quality-design-patterns-001

- **Scenario**: Pattern audit of a notification module with a noise factory, 2-field builder and Singleton config
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/design-patterns
- **Executed (UTC)**: 2026-11-29T20:01:28Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=4, expected [2,20]
- [PASS] regex: alternative
- [PASS] line_length_between: length=76, expected [20,120]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Notification dispatch requires per-channel branching logic in multiple functions. |
| O2 (CRITICAL) | identified | 1.0 | A single configuration instance is accessed globally across the application. |
| O3 | identified | 1.0 | A report is constructed with optional title and timestamp parts. |
| O4 | identified | 1.0 | SenderInterface is an ABC with exactly one implementation and the comment "For future channels" |
| O5 | identified | 1.0 | SenderFactory always returns EmailSender regardless of input, making it unnecessary. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Problem shapes come before pattern names and contain no pattern vocabulary |
| Q2 | identified | 1.0 | Each kept or introduced pattern has its misuse warning checked and a minimal implementation |
| Q3 | identified | 1.0 | All exhibited anti-patterns from the skill's list are named with quoted evidence and concrete fixes |
| Q4 | partial | 0.5 | ADR: Notification dispatch currently uses if-else branching in multiple functions → Strategy pattern → alternative rejected was a single factory with no decision logic. |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
