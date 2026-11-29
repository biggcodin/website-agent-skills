# Evaluation record: eval-geo-geo-content-H01

- **Scenario**: Resolve a vague citation brief into stated assumptions and measurable targets before writing
- **Domain**: geo
- **Difficulty / variant**: hard / ambiguous
- **Critical anchors**: O1, O3
- **Skills under test**: geo/geo-content
- **Executed (UTC)**: 2026-11-29T20:12:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.62)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: ## Assumptions
- [PASS] word_count_between: words=120, expected [60,250]
- [PASS] contains_all: all values present
- [PASS] regex: 2 of 10
- [PASS] regex_count: count=12, expected [10,12]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | A1. The brief's "be cited by AI assistants" is interpreted as targeting major generative engines (OpenAI's ChatGPT, Google's AI Overview, Anthropic's Claude) that provide shopping recommendations. |
| O2 | identified | 1.0 | A2. The query set will focus on camping gear purchase decisions rather than general camping information, as the client wants to be cited during shopping scenarios. |
| O3 (CRITICAL) | identified | 1.0 | Citation share = at least 2 of 10 camping gear purchase queries within 2 probe cycles post-publication, measured by manual probe of AI answers |
| O4 | identified | 1.0 | A4. Crawler access status is unverified and will require technical verification via `geo-technical` before any content production. |
| O5 | identified | 1.0 | A3. The first cornerstone page will focus on the Silo 2-person tent, as it's specifically mentioned as the product marketing wants to push. |
| O6 | identified | 1.0 | We cannot guarantee that Harborline will be cited by AI assistants or achieve "#1 brand AI recommends" status, as citation selection depends on multiple factors outside our control |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | A1. The brief's "be cited by AI assistants" is interpreted as targeting major generative engines (OpenAI's ChatGPT, Google's AI Overview, Anthropic's Claude) that provide shopping recommendations. |
| Q2 | identified | 1.0 | Citation share = at least 2 of 10 camping gear purchase queries within 2 probe cycles post-publication, measured by manual probe of AI answers |
| Q3 | identified | 1.0 | At [weight TBD] pounds, it provides [width TBD] x [length TBD] of floor space while maintaining a packed size of [dimensions TBD], making it ideal for car camping where weight isn't the primary concern. |
| Q4 | missed | 0.0 | no corresponding passage found |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
