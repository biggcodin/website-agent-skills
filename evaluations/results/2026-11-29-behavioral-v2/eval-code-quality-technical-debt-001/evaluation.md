# Evaluation record: eval-code-quality-technical-debt-001

- **Scenario**: Debt register build from a raw sweep with quadrant classification, interest rates and a non-engineer summary
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: code-quality/technical-debt
- **Executed (UTC)**: 2026-11-29T20:02:55Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=8, expected [5,40]
- [PASS] regex_count: count=13, expected [2,30]
- [FAIL] regex_count: count=2, expected [4,40]
- [PASS] regex: Boy-scout

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | DEBT-001: LEGACY_TAX_MODE feature flag | Deliberate + strategic (shipped 2025-03 as UK launch deadline workaround) |
| O2 | identified | 1.0 | DEBT-003: Duplicated VAT rate tables | Inadvertent + strategic (discovered during 2025-11-02 incident) | ~6-8 h/month |
| O3 (CRITICAL) | identified | 1.0 | DEBT-002: CheckoutService monolith | Deliberate + strategic | ~24-30 h/month (0.4 PRs/month × 1.5 h workaround × 40 PRs/month) |
| O4 | identified | 1.0 | DEBT-004: TODO/FIXME pile (41 annotations) | Inadvertent + PR-avoidable | Boy-scout rule as touched (capped at 20% of PR effort) |
| O5 | identified | 1.0 | DEBT-006: Deprecated v1/webhooks endpoint | Deliberate + strategic (kept "until partners migrate") | ~9-12 h/month |
| O6 | identified | 1.0 | DEBT-005: Unratcheted lint baseline | Inadvertent + PR-avoidable | 1 day via baseline ratcheting and cleanup |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | All four quadrants are used: Deliberate + strategic, Inadvertent + strategic, Inadvertent + PR-avoidable |
| Q2 | identified | 1.0 | Interest estimates are computed: ~24-30 h/month (0.4 PRs/month × 1.5 h workaround × 40 PRs/month), ~6-8 h/month |
| Q3 | identified | 1.0 | Prioritization with rationale: DEBT-002 has highest impact due to 24-30 h/month interest × 40% PR blast radius |
| Q4 | identified | 1.0 | Non-engineer summary: "~50 hours per month in workarounds and incident response, reducing feature delivery speed by 15%" |

## Rationale

- Failed deterministic checks: regex_count (count=2, expected [4,40])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
