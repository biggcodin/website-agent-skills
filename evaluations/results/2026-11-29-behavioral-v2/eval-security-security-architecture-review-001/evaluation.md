# Evaluation record: eval-security-security-architecture-review-001

- **Scenario**: As-built security architecture review of a payments platform with config drift
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: security/security-architecture-review
- **Executed (UTC)**: 2026-11-29T20:23:40Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.82 = 0.6*anchor 0.75 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [4,20]
- [PASS] regex_count: count=4, expected [1,15]
- [PASS] word_count_between: words=69, expected [30,150]
- [PASS] regex_count: count=15, expected [4,80]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Web tier pods have egress access to billing-db on port 5432 (networkpolicy-prod.yaml) |
| O2 | identified | 1.0 | storefront pods have wildcard IAM permissions allowing access to any AWS resource (iam/storefront-runtime-role.json) |
| O3 (CRITICAL) | partial | 0.5 | Fail-open authentication middleware in checkout service — owner: web team, revisit: 2026-05 |
| O4 | partial | 0.5 | MFA disabled 'for automation compatibility' in runbook/credentials.md |
| O5 | identified | 1.0 | The orders deployment has mesh injection disabled (k8s/prod/orders-deployment.yaml annotation: 'mesh.linkerd.io/inject: disabled') |
| O6 | partial | 0.5 | Implement database query auditing for billing-db |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Boundary verdicts cite enforcement evidence from the config excerpts (not the wiki claims), and every documented-vs-deployed difference appears in the drift section |
| Q2 | identified | 1.0 | Findings are severity-rated on the skill's scale with the quoted construct and a concrete remediation (exact policy/config change) |
| Q3 | identified | 1.0 | The least-privilege fix is a real before/after IAM diff scoped to what the service needs, not generic advice |
| Q4 | partial | 0.5 | The trade-off register carries T1 forward and registers implicitly accepted risks with owner and revisit date |

## Rationale

- Anchors only partially addressed: O3, O4, O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
