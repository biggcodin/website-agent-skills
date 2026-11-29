# Evaluation record: eval-security-secrets-management-001

- **Scenario**: Secrets audit pack — live keys in config, fork-reachable CI workflow, history-only Stripe key: triage and revoke-first
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/secrets-management
- **Executed (UTC)**: 2026-11-29T21:34:46Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [FAIL] regex_count: count=6, expected [0,0]
- [PASS] contains_all: all values present
- [PASS] regex: mask
- [PASS] regex_count: count=4, expected [1,20]
- [PASS] regex: revoke

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | AWS_ACCESS_KEY_ID | src/config.py (line 15) | confirmed-live | Critical | Secret manager/vault |
| O2 (CRITICAL) | identified | 1.0 | STRIPE_LIVE_KEY | src/config.py (commit 9f2c1e7) | historical | Critical | Secret manager/vault |
| O3 | identified | 1.0 | Add `set +x` before secret usage in scripts
Use GitHub's built-in secret masking in logs |
| O4 | identified | 1.0 | Add `if: github.event.pull_request.head.repo.full_name == github.repository` to secret-using steps |
| O5 | identified | 1.0 | STRIPE_TEST_KEY | tests/fixtures.py (line 8) | test-fixture | Medium | Environment vars (test-only) |
| O6 | identified | 1.0 | AWS_ACCESS_KEY_ID (AKIAIO5FAKEFAKEFAKE)
AWS_SECRET_ACCESS_KEY (FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeNOTREAL) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | DATABASE_URL | src/config.py (line 19) | confirmed-live | Critical | Secret manager/vault
SLACK_WEBHOOK_URL | src/config.py (line 29) | confirmed-live | High | Secret manager/vault |
| Q2 | identified | 1.0 | 1. **AWS credentials (AKIAIO5FAKEFAKEFAKE / FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeNOTREAL)**
   - Revoke AWS access key immediately |
| Q3 | identified | 1.0 | CI deploy token | CI secrets | CI secret store | Pipeline-only credential
Slack webhook URL (CI) | CI secrets | CI secret store | Pipeline-only credential |
| Q4 | identified | 1.0 | Add gitleaks pre-commit hook
Allowlist for test fixtures (tests/fixtures.py with STRIPE_TEST_KEY pattern) |

## Rationale

- CRITICAL format check(s) failed: count=6, expected [0,0] -> status forced to Fail.
- Failed deterministic checks: regex_count (count=6, expected [0,0])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
