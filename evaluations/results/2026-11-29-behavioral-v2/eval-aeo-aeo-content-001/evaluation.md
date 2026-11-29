# Evaluation record: eval-aeo-aeo-content-001

- **Scenario**: Restructure a support FAQ draft into question-first extractable answer blocks
- **Domain**: aeo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: aeo/aeo-content
- **Executed (UTC)**: 2026-11-29T19:34:03Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.88 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [5,7]
- [PASS] word_count_between: words=60, expected [40,60]
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] contains_all: all values present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Draft section | Status | New heading | Shipping details | rewrite | ### How long does shipping take? |
| O2 (CRITICAL) | identified | 1.0 | Standard shipping takes 4-6 business days from order confirmation to delivery. |
| O3 | identified | 1.0 | How much does shipping cost? | Shipping times and costs | split | ### How much does shipping cost? |
| O4 | missed | 0.0 | To cancel your subscription, open your account portal and use the membership controls. |
| O5 | identified | 1.0 | How do I cancel my subscription? | Subscription management | rewrite | ### How do I cancel my subscription? |
| O6 | identified | 1.0 | Do you ship to Alaska and Hawaii? | Not explicitly addressed | new | ### Do you ship to Alaska and Hawaii? |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Standard shipping takes 4-6 business days, flat $7.95, 30-day return window, billing on the anniversary of the first box. |
| Q2 | partial | 0.5 | To cancel your subscription, open your account portal and use the membership controls. |
| Q3 | identified | 1.0 | How long does shipping take? | How do I cancel my subscription? | What is your return window? |
| Q4 | identified | 1.0 | The current CMS renders all Q&As inside a JS-only accordion that creates empty HTML shells with no visible content to crawlers. |

## Rationale

- Anchors missed entirely: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
