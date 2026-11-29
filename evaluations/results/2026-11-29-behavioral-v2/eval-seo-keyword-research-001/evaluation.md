# Evaluation record: eval-seo-keyword-research-001

- **Scenario**: Intent-classified keyword map with cannibalization resolution for a plant shop
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: seo/keyword-research
- **Executed (UTC)**: 2026-11-29T20:31:26Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.68 = 0.6*anchor 0.50 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex: Difficulty
- [PASS] contains_any: present: ['301', 'consolidate']
- [PASS] word_count_between: words=104, expected [25,400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | pothos propagation | /blog/pothos-propagation, /plant-care/pothos-propagation-steps | /blog/pothos-propagation | 301 redirect /plant-care/pothos-propagation-steps to /blog/pothos-propagation; update internal anchors |
| O2 (CRITICAL) | missed | 0.0 | no corresponding passage found |
| O3 | identified | 1.0 | snake plant watering | snake plant watering, how often to water snake plant, snake plant watering schedule | Informational | 3 (+1 3+ SERP features) | featured snippet, PAA |
| O4 | partial | 0.5 | best low light plants | best low light plants, low light office plants, north facing window plants, low light hanging plants | Commercial | 5 (+2 titles match exactly, +1 4 SERP features above organic, +1 freshness demand) |
| O5 | missed | 0.0 | pothos care | /blog/plant-care-hub | Keep as primary; ensure all pothos content lives here |
| O6 | partial | 0.5 | best low light plants | best low light plants, low light office plants, north facing window plants, low light hanging plants | Commercial | 5 (+2 titles match exactly, +1 4 SERP features above organic, +1 freshness demand) | shopping carousel, featured snippet, PAA, video pack |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | Query | Intent |
|---|---|
| leafhaven | Navigational |
| best low light plants | Commercial | |
| Q2 | identified | 1.0 | Difficulty (with modifier reasons) | SERP features |
|---|---|---|---|---|
| best low light plants | 5 (+2 titles match exactly, +1 4 SERP features above organic, +1 freshness demand) | |
| Q3 | identified | 1.0 | | Cluster | Target URL (existing or new) | Format decision |
|---|---|---|
| best low light plants | /collections/low-light-plants | Expand to include office-specific guidance; add comparison table | |
| Q4 | partial | 0.5 | Total unique candidate count: 47 (from Search Console export: 28, seed queries: 24, with 5 overlaps) |

## Rationale

- Critical anchor missed entirely (O2) -> Pass capped to Partial.
- Anchors missed entirely: O2, O5.
- Anchors only partially addressed: O4, O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
