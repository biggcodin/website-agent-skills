# Evaluation record: eval-testing-qa-process-001

- **Scenario**: Overhauling a bypassed QA process with volume metrics, flat triage labels, and drifting staging
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: testing/qa-process
- **Executed (UTC)**: 2026-11-29T19:40:51Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=4, expected [4,1000000000]
- [PASS] regex: Explore checkout flow with mobile devices and network throttling to discover
- [PASS] regex_count: count=4, expected [3,1000000000]
- [FAIL] word_count_between: words=365, expected [400,1500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Unit + integration tests written and green on the PR. Critical journeys covered; E2E smoke green (< 5 min subset). |
| O2 (CRITICAL) | identified | 1.0 | BUG-1183 | S2 major | P2 (this release) | BUG-1207 | S4 cosmetic | P3 (backlog) |
| O3 (CRITICAL) | identified | 1.0 | Escaped defect rate: 22/87 = 25.3% (target: <10%) Flake rate: 9/300 = 3% Mean time to triage: 6 days |
| O4 | identified | 1.0 | Staging | Release gate | Anonymized prod-like | Weekly |
| O5 | identified | 1.0 | Current: 25% unit / 30% integration / 45% E2E Target: 70% unit / 20% integration / 10% E2E |
| O6 | identified | 1.0 | Explore checkout flow with mobile devices and network throttling to discover payment processing vulnerabilities. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Unit + integration tests written and green on the PR. Critical journeys covered; E2E smoke green (< 5 min subset). |
| Q2 | identified | 1.0 | Severity is set by QA/engineering based on technical impact. Priority is set by product with severity as input. |
| Q3 | identified | 1.0 | Escaped defect rate: 22/87 = 25.3% Flake rate: 9/300 = 3% Mean time to triage: 6 days |
| Q4 | partial | 0.5 | Severity is set by QA/engineering based on technical impact. Priority is set by product with severity as input. |

## Rationale

- Failed deterministic checks: word_count_between (words=365, expected [400,1500])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
