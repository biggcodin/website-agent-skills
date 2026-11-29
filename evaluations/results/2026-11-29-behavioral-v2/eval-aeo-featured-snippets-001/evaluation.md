# Evaluation record: eval-aeo-featured-snippets-001

- **Scenario**: Build format-matched extractable blocks and win/defend actions from a snippet worksheet
- **Domain**: aeo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: aeo/featured-snippets
- **Executed (UTC)**: 2026-11-29T19:52:16Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.86 = 0.6*anchor 0.83 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] word_count_between: words=37, expected [40,60]
- [PASS] regex_count: count=6, expected [5,9]
- [PASS] regex_count: count=21, expected [3,60]
- [PASS] contains_any: present: ['0.5%', '$3-$7', '$5-$12']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Backer board is a cementitious panel that provides a stable, moisture-resistant substrate for tile installation. |
| O2 (CRITICAL) | identified | 1.0 | 1. Prepare the surface by cleaning old caulk and ensuring the tub and tile are completely dry. |
| O3 | identified | 1.0 | | Feature | Ceramic Tile | Porcelain Tile |
|---|---|---|
| Water absorption | 0.5% or more | Under 0.5% | |
| O4 | identified | 1.0 | what is a kitchen work triangle | (no snippet) | (none shown) | 23 | defer | |
| O5 | identified | 1.0 | For the held water pressure snippet, we will keep the extractable block stable and reject the proposed content calendar edit |
| O6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Backer board is a cementitious panel that provides a stable, moisture-resistant substrate for tile installation. |
| Q2 | identified | 1.0 | Water absorption | 0.5% or more | Under 0.5% | Price per sq ft (installed) | $3-$7 | $5-$12 |
| Q3 | identified | 1.0 | what is a kitchen work triangle | (no snippet) | (none shown) | 23 | defer | |
| Q4 | identified | 1.0 | 1. Prepare the surface by cleaning old caulk and ensuring the tub and tile are completely dry. |

## Rationale

- CRITICAL format check(s) failed: words=37, expected [40,60] -> status forced to Fail.
- Failed deterministic checks: word_count_between (words=37, expected [40,60])
- Anchors missed entirely: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
