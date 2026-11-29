# Evaluation record: eval-ui-ux-user-journey-mapping-001

- **Scenario**: Current-state onboarding journey map from a funnel-and-verbatim evidence pack
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: ui-ux/user-journey-mapping
- **Executed (UTC)**: 2026-11-29T20:42:31Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=14, expected [4,1000000000]
- [PASS] regex: We believe users leave because verification emails are not being delivered or are being marked as spam; verify via
- [PASS] regex_count: count=4, expected [2,1000000000]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Data source connected: 48%; largest single-step drop; median time on step: 14 minutes (OBSERVED) |
| O2 (CRITICAL) | identified | 1.0 | "I clicked 'Connect data' and got a wall of 31 integration logos in no particular order — I couldn't tell which one was mine." | Emotion: 2 |
| O3 (CRITICAL) | identified | 1.0 | The Invite teammates step has NO verbatims, NO tickets, and NO session recordings tagged to it (INFERRED) |
| O4 | identified | 1.0 | 12 Zendesk tickets report "email not received" (OBSERVED) |
| O5 | partial | 0.5 | "The sample dataset loaded with one click and I had a chart to show my boss the same afternoon." | Emotion: ~3 |
| O6 | identified | 1.0 | ends: first dashboard shared with a teammate OR abandoned >24 h. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | Stage | Actions | Touchpoints | Verbatims | Emotion | Drop-off | |
| Q2 | partial | 0.5 | The Invite teammates step has NO verbatims, NO tickets, and NO session recordings tagged to it (INFERRED) |
| Q3 | identified | 1.0 | verify via email deliverability testing and inbox placement checks for the no-reply@waveform.io address. |
| Q4 | identified | 1.0 | S2 -->|22% exit: email not received| E1((Exit: abandoned)) |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
