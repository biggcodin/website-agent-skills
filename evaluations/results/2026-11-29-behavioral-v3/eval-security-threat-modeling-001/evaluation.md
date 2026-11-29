# Evaluation record: eval-security-threat-modeling-001

- **Scenario**: STRIDE threat model of a member portal spec with trusted-webhook and over-broad export gaps
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/threat-modeling
- **Executed (UTC)**: 2026-11-29T21:42:09Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.85 = 0.6*anchor 0.80 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=20, expected [6,40]
- [PASS] regex_count: count=37, expected [3,80]
- [PASS] word_count_between: words=155, expected [25,180]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | PayEdge webhooks could be forged without HMAC verification | High | Medium | High | Planned control: TM-130 (ticket #4574, owner: security@club.example) |
| O2 (CRITICAL) | partial | 0.5 | Staff actions in admin console are not logged | Medium | Medium | Medium | Planned control: TM-135 (ticket #4579, owner: dev-lead@club.example) |
| O3 | partial | 0.5 | SalesLoop API token could be exposed in logs or error messages | Low | Medium | Low | Planned control: TM-133 (ticket #4577, owner: dev-lead@club.example) |
| O4 | identified | 1.0 | Shared team password could be compromised | High | High | High | Planned control: TM-134 (ticket #4578, owner: security@club.example) |
| O5 | identified | 1.0 | webhook-retry-queue (Redis) is treated as holding personal data until classification is assigned |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | [Browser] --HTTPS/session-cookie--> [Portal API] --SQL/TLS--> [(members-db)] ... Trust boundaries: - TB1: Browser ↔ Portal API |
| Q2 | identified | 1.0 | | TM-1 | Portal API | TB1 | Spoofing | Member identity could be stolen | Medium | High | High | |
| Q3 | partial | 0.5 | Planned control: TM-130 (ticket #4574, owner: security@club.example) | Planned |
| Q4 | identified | 1.0 | webhook-retry-queue (Redis) is treated as holding personal data until classification is assigned |

## Rationale

- Anchors only partially addressed: O2, O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
