# Evaluation record: eval-code-quality-software-architecture-001

- **Scenario**: Architecture evaluation of a storefront whose domain imports Stripe and whose hub module has 9 importers
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O5
- **Skills under test**: code-quality/software-architecture
- **Executed (UTC)**: 2026-11-29T20:02:39Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 0.90 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [3,40]
- [PASS] regex: Import linter
- [PASS] word_count_between: words=660, expected [350,1150]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | `domain/billing/invoice.py` → `stripe_sdk`, `sqlalchemy` (infra/db), `infra/payments.refunder` - **VIOLATION**: Domain layer importing infrastructure directly. |
| O2 | identified | 1.0 | `billing/reports.py` (9 importers, ≥ 8 boundary-review threshold) |
| O3 | identified | 1.0 | `infra/notifications` (3 unrelated change reasons → split by responsibility) |
| O4 | partial | 0.5 | Features F1 (promo codes, 7 modules) and F5 (guest checkout, 8 modules) each touched 5+ modules |
| O5 (CRITICAL) | identified | 1.0 | Fitness functions are concrete CI checks (linter rule text, budget numbers, contract-test targets) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | 1. `domain/billing/invoice.py` → `stripe_sdk`, `sqlalchemy` (infra/db), `infra/payments.refunder` - **VIOLATION**: Domain layer importing infrastructure directly. |
| Q2 | identified | 1.0 | `billing/reports.py` (9 importers, ≥ 8 boundary-review threshold) |
| Q3 | identified | 1.0 | ## Status     accepted (2026-01-31)
## Context    Domain/billing directly imports stripe_sdk and infra dependencies |
| Q4 | identified | 1.0 | 1. **Dependency direction rule**
   - **CI check**: Import linter rule forbidding `domain → infra` imports. |

## Rationale

- Anchors only partially addressed: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
