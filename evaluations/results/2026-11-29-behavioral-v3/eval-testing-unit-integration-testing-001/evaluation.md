# Evaluation record: eval-testing-unit-integration-testing-001

- **Scenario**: Rewriting weak user-service tests with zero assertions, mock-order checks, and an integration tour
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O5
- **Skills under test**: testing/unit-integration-testing
- **Executed (UTC)**: 2026-11-29T21:35:24Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=6, expected [3,1000000000]
- [PASS] regex: parametrize
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] word_count_between: words=832, expected [300,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | `test_export_generates_file` (line 18) | Zero-assertion test; snapshot would be better | Audit assertion quality | Add assertion on observable outcome |
| O2 (CRITICAL) | identified | 1.0 | `test_signup_internal_order` (line 42) | Mock-verification of internal call sequence | Mock policy | Remove; test outcomes instead of internal order |
| O3 | identified | 1.0 | `test_bad_email_1/2/3` (lines 27-34) | Three separate tests for same behavior | Parameterize variations | Combine into one parameterized test |
| O4 | identified | 1.0 | `test_user_lifecycle_tour` (line 55) | "Integration tour" test against shared DB | Integration scoping | Replace with narrow integration test with per-test schema |
| O5 (CRITICAL) | identified | 1.0 | `test_signup_sends_welcome_email` with its mailer mock-verification is a legitimate mock under the fakes-vs-mocks policy |
| O6 | identified | 1.0 | line coverage 62%, branch coverage 41%; the gaps are the error branches in validate_email and export |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | test_validate_email_partitions, test_signup_creates_user_with_correct_state, test_signup_sends_welcome_email |
| Q2 | identified | 1.0 | class FakeUserRepo: In-memory fake for testing repository behavior |
| Q3 | identified | 1.0 | Every finding maps to the correct skill rule (assertion quality, fakes-vs-mocks, parameterization, integration scoping, flake) |
| Q4 | identified | 1.0 | test_trial_expiry_with_fixed_clock, test_user_integration_with_ephemeral_db |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
