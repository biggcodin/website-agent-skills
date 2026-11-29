# Evaluation record: eval-aeo-featured-snippets-001

- **Scenario**: Build format-matched extractable blocks and win/defend actions from a snippet worksheet
- **Domain**: aeo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: aeo/featured-snippets
- **Executed (UTC)**: 2026-11-29T21:35:53Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.88 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] word_count_between: words=46, expected [40,60]
- [PASS] regex_count: count=5, expected [5,9]
- [PASS] regex_count: count=13, expected [3,60]
- [PASS] contains_any: present: ['0.5%']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Backer board is a rigid panel made of cement or fiberglass that provides a stable, moisture-resistant substrate for tile installation |
| O2 (CRITICAL) | identified | 1.0 | 1. Hold the caulk gun at a consistent 45-degree angle for an even application |
| O3 | identified | 1.0 | | Attribute | Porcelain Tile | Ceramic Tile |
|---|---|---|
| Water absorption | Under 0.5% | 3-7% | |
| O4 | identified | 1.0 | what is a kitchen work triangle | (no snippet) | (none shown) | 23 | defer | |
| O5 | identified | 1.0 | Explicitly reject the content calendar proposal to "convert the water-pressure list into a flowing paragraph" |
| O6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Backer board is a rigid panel made of cement or fiberglass that provides a stable, moisture-resistant substrate |
| Q2 | identified | 1.0 | | Water absorption | Under 0.5% | 3-7% |
| Price per sq ft (installed) | $5-12 | $3-7 | |
| Q3 | identified | 1.0 | what is a kitchen work triangle | (no snippet) | (none shown) | 23 | defer | |
| Q4 | partial | 0.5 | 1. Hold the caulk gun at a consistent 45-degree angle for an even application |

## Rationale

- Anchors missed entirely: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
