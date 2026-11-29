# Evaluation record: eval-testing-e2e-testing-001

- **Scenario**: Fixing the flaky checkout E2E test with sleeps, brittle selectors, and retry inflation
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O5
- **Skills under test**: testing/e2e-testing
- **Executed (UTC)**: 2026-11-29T19:40:43Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=9, expected [2,1000000000]
- [PASS] regex: runId
- [PASS] regex_count: count=2, expected [0,2]
- [PASS] word_count_between: words=911, expected [300,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Using arbitrary sleep (waitForTimeout 3000) | Rule violation: "Wait for state, never for time. Replace every arbitrary sleep with a condition." |
| O2 | identified | 1.0 | Using nth-child selector (div:nth-child(4)) | Rule violation: "Never use generated CSS/XPath paths or nth-child chains." |
| O3 | identified | 1.0 | Using a shared team account (qa-bot@shop.example) for all tests | Rule violation: "Set up data explicitly. Create test data through the API or a seeding script — not by clicking through the UI. Names unique per run so parallel runs never collide." |
| O4 | identified | 1.0 | Creating test user by clicking through signup UI | Rule violation: "Set up data explicitly. Create test data through the API or a seeding script — not by clicking through the UI." |
| O5 (CRITICAL) | identified | 1.0 | Asserting on element that might be in transition state | Rule violation: "Is the assertion made on state that transitions (loading → loaded)?" |
| O6 | identified | 1.0 | Retry setting: Reduce from 5 to 2 retries with justification: The current high retry count (5) masks the underlying issues rather than fixing them. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The fixed test is complete and runnable in principle (no placeholders), with one behavior per flow step and assertions on what the user observes |
| Q2 | identified | 1.0 | The diagnosis follows the checklist order and separates confirmed cause from secondary risk using the report's evidence |
| Q3 | partial | 0.5 | Browser matrix cites the analytics percentages and maps tiers to run frequency (PR vs nightly) exactly as the skill prescribes |
| Q4 | identified | 1.0 | No defects invented beyond the inputs, and no planted defect is silently dropped |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
