# Evaluation record: eval-testing-unit-integration-testing-001

- **Scenario**: Rewriting weak user-service tests with zero assertions, mock-order checks, and an integration tour
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O5
- **Skills under test**: testing/unit-integration-testing
- **Executed (UTC)**: 2026-11-29T19:41:07Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=4, expected [3,1000000000]
- [PASS] regex: parametrize
- [FAIL] regex_count: count=2, expected [0,0]
- [PASS] word_count_between: words=815, expected [300,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | `test_export_generates_file` (line 19) | No assertions - zero-assertion test | Audit assertion quality | Add assertions on observable outcomes or remove test |
| O2 (CRITICAL) | identified | 1.0 | `test_signup_internal_order` (line 40) | Mock-verification of internal call sequence | Fakes-vs-mocks policy | Remove or replace with outcome-based test |
| O3 | identified | 1.0 | All email validation tests (lines 26-34) | Copy-pasted variations | Parameterized cases | Consolidate into parameterized test |
| O4 | identified | 1.0 | `test_user_lifecycle_tour` (line 57) | Full integration tour against shared DB | Integration scoping | Narrow to single integration point per test |
| O5 (CRITICAL) | identified | 1.0 | `mailer = Mock(Mailer)` in `test_signup_sends_welcome_email` | Keep | Observable interaction that is the requirement (email sending) |
| O6 | identified | 1.0 | - **Target branches**: The error branches in `validate_email` and `export` function, as indicated by the low branch coverage (41%). |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Rewritten tests follow AAA, one behavior per test, and the test_<subject>_<scenario>_<expected> naming pattern |
| Q2 | identified | 1.0 | The fake repo in the rewritten signup test is a working in-memory implementation, and assertions target what the caller observes |
| Q3 | identified | 1.0 | Every finding maps to the correct skill rule (assertion quality, fakes-vs-mocks, parameterization, integration scoping, flake) |
| Q4 | identified | 1.0 | Wall-clock dependency addressed with fixed clock injection in test_trial_expires_with_fixed_clock |

## Rationale

- CRITICAL format check(s) failed: count=2, expected [0,0] -> status forced to Fail.
- Failed deterministic checks: regex_count (count=2, expected [0,0])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
