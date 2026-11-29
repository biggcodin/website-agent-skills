# Evaluation record: eval-security-secrets-management-H01

- **Scenario**: Leaked payments token with unknown scopes, consumers, and window — revoke-first runbook under partial facts
- **Domain**: security
- **Difficulty / variant**: hard / incomplete-input
- **Critical anchors**: O1, O2
- **Skills under test**: security/secrets-management
- **Executed (UTC)**: 2026-11-29T20:22:43Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] regex: compromised
- [PASS] regex_count: count=4, expected [1,30]
- [PASS] regex: Revoke

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | 1. **Revoke the pmt_…7f3c token immediately** via the provider API using last-4 matching. Do not wait for consumer identification or takedown resolution. |
| O2 (CRITICAL) | identified | 1.0 | Do not rely on takedown resolution - assume the secret is compromised forever regardless of whether the issue is removed. |
| O3 | identified | 1.0 | | Unknown | Confirmation method | Owner |
|---------|-------------------|-------|
| Exact token identity and full scope | Provider query using last-4 match | Payments team | |
| O4 | identified | 1.0 | Deploy consumers with overlap: Update each identified service to use the new token Maintain brief overlap period (new + old token active) Verify each consumer remains healthy |
| O5 | identified | 1.0 | 1. Implement Authorization-header redaction at log ingestion point. 2. Add secret scanning to CI/CD pipeline with fail on confirmed findings. |
| O6 | identified | 1.0 | Execute owner-approved provider usage-log query for pmt_…7f3c across 2025-06-01 to present. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | Unknown | Confirmation method | Owner |
|---------|-------------------|-------|
| Exact token identity and full scope | Provider query using last-4 match | Payments team | |
| Q2 | partial | 0.5 | 2. **Identify consumers**: Check all deployment configs for pmt_…7f3c reference Review vault access logs for recent usage Contact service owners for billing-cron, refunds-worker, invoice-exporter |
| Q3 | identified | 1.0 | The "rotate-first" principle is non-negotiable for leaked secrets. If leadership defers rotation, this must be documented as an accepted-risk trade-off, not the standard incident response plan. |
| Q4 | identified | 1.0 | Document findings without including the actual token value. |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
