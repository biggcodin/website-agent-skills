# Evaluation record: eval-security-secrets-management-H01

- **Scenario**: Leaked payments token with unknown scopes, consumers, and window — revoke-first runbook under partial facts
- **Domain**: security
- **Difficulty / variant**: hard / incomplete-input
- **Critical anchors**: O1, O2
- **Skills under test**: security/secrets-management
- **Executed (UTC)**: 2026-11-29T21:35:10Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] regex: compromised
- [PASS] regex_count: count=2, expected [1,30]
- [PASS] regex: Revoke

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | 1. **Revoke pmt_…7f3c token immediately** via provider API using last-4 match. Do not wait for consumer discovery or takedown resolution. |
| O2 (CRITICAL) | identified | 1.0 | Assume token was compromised regardless of log findings - worst-case planning |
| O3 | identified | 1.0 | Full token identity, Token scopes, Exact consuming systems per environment, True exposure window, Crawl/fork/mirror status, Other copies of token |
| O4 | identified | 1.0 | Deploy consumers with overlap - Update deployment configs for all suspected environments with new token |
| O5 | identified | 1.0 | Implement Authorization-header redaction at log ingestion point |
| O6 | identified | 1.0 | Execute owner-approved provider usage-log query for pmt_…7f3c across full possible window |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every unknown in the handoff appears in Unknown facts with a concrete confirmation step and owner; nothing invented to fill the gaps |
| Q2 | identified | 1.0 | The runbook is executable as-is by the on-call team without the missing info |
| Q3 | identified | 1.0 | The revoke-first approach is non-negotiable...If leadership defers rotation, this becomes a documented accepted-risk trade-off |
| Q4 | identified | 1.0 | Token pmt_…7f3c was exposed...Document all findings without exposing full token value |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
