# Evaluation record: eval-geo-geo-content-H01

- **Scenario**: Resolve a vague citation brief into stated assumptions and measurable targets before writing
- **Domain**: geo
- **Difficulty / variant**: hard / ambiguous
- **Critical anchors**: O1, O3
- **Skills under test**: geo/geo-content
- **Executed (UTC)**: 2026-11-29T21:37:22Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: ## Assumptions
- [PASS] word_count_between: words=208, expected [60,250]
- [PASS] contains_all: all values present
- [PASS] regex: 3 of 10
- [PASS] regex_count: count=12, expected [10,12]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The brief's vague goal 'to be cited by AI assistants when people shop for camping gear' is resolved to target the three most-used generative shopping assistants: ChatGPT (with web browsing), Google's AI Overviews, and Amazon's Rufus. |
| O2 | identified | 1.0 | The brief's unspecified query set is resolved to focus on high-intent camping gear purchase questions, prioritizing tent-related queries (as the brief mentions tents get the most searches) while covering the full product range for comprehensive coverage. |
| O3 (CRITICAL) | identified | 1.0 | Citation rate = 3 of 10 target queries within 60 days, measured by manual probe of each engine's top 3 answers for each query |
| O4 | partial | 0.5 | The brief's unverified crawler access is resolved to assume technical accessibility but requires verification via the `geo-monitoring` probe before any content promotion |
| O5 | identified | 1.0 | The brief's unspecified page choice is resolved to create a cornerstone page titled 'How to Choose the Best Camping Tent' featuring the Silo 2-person tent as the primary example, as this aligns with marketing's priority product and addresses the highest-search volume category. |
| O6 | identified | 1.0 | We cannot guarantee that Harborline will be cited by AI assistants, as citation selection depends on multiple factors outside our control including engine-specific algorithms, content corroboration from other sources, and crawl/index timing. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | A1: The brief's vague goal 'to be cited by AI assistants when people shop for camping gear' is resolved to target the three most-used generative shopping assistants... |
| Q2 | identified | 1.0 | Citation rate = 3 of 10 target queries within 60 days, measured by manual probe of each engine's top 3 answers for each query |
| Q3 | identified | 1.0 | At [weight TBD], it offers [storage space TBD] of interior volume with a [height TBD] ceiling height. Its [material TBD] rainfly provides [waterproof rating TBD] protection while [ventilation feature TBD] reduces condensation. |
| Q4 | partial | 0.5 | requires verification via the `geo-monitoring` probe before any content promotion, as the brief mentions no known technical barriers but provides no confirmed crawlability status |

## Rationale

- Anchors only partially addressed: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
