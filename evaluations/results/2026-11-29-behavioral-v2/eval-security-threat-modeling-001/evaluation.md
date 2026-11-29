# Evaluation record: eval-security-threat-modeling-001

- **Scenario**: STRIDE threat model of a member portal spec with trusted-webhook and over-broad export gaps
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/threat-modeling
- **Executed (UTC)**: 2026-11-29T20:24:35Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.76 = 0.6*anchor 0.60 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=12, expected [6,40]
- [PASS] regex_count: count=20, expected [3,80]
- [PASS] word_count_between: words=159, expected [25,180]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | An attacker could forge PayEdge webhook messages to trigger false payment confirmations | Low | High | High | Planned control: TM-006 (ticket #1239, owner: Security Team) |
| O2 (CRITICAL) | partial | 0.5 | Unintended exposure of all member data via CSV export | Medium | High | High | Planned control: TM-005 (ticket #1238, owner: Membership Team) |
| O3 | partial | 0.5 | An attacker could manipulate data sent to SalesLoop via API token compromise | Medium | Medium | Medium | Planned control: TM-007 (ticket #1240, owner: Dev Team) |
| O4 | missed | 0.0 | no corresponding passage found |
| O5 | identified | 1.0 | The webhook-retry-queue (Redis) is treated as holding personal data until classification is confirmed |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | [Browser] --HTTPS/PII--> [Portal API] --SQL/TLS--> [(members-db)] | TB1: Browser ↔ Portal API (authentication boundary) |
| Q2 | identified | 1.0 | An attacker could impersonate a legitimate member via compromised or forged OIDC tokens | Medium | High | High |
| Q3 | identified | 1.0 | Planned control: TM-001 (ticket #1234, owner: Security Team) | Open |
| Q4 | identified | 1.0 | Repudiation not applicable to members-db (no direct user interaction) |

## Rationale

- Anchors missed entirely: O4.
- Anchors only partially addressed: O2, O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
