# Evaluation record: eval-geo-001

- **Scenario**: Rewrite an article for generative-engine citability
- **Domain**: geo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: geo/geo-content
- **Executed (UTC)**: 2026-11-29T20:12:06Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.88 = 0.6*anchor 0.80 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: 2.7 liter
- [PASS] regex_count: count=0, expected [0,1]
- [PASS] regex: National Academies

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| G1 | identified | 1.0 | Most healthy adults should consume approximately 2.7 liters (91 ounces) of total water per day for women and 3.7 liters (125 ounces) for men |
| G2 | identified | 1.0 | The U.S. National Academies of Sciences, Engineering, and Medicine recommends that men consume approximately 3.7 liters (125 ounces) of total water per day |
| G3 | identified | 1.0 | Q: How does coffee count toward daily water intake? A: Coffee and caffeinated beverages do contribute to daily hydration |
| G4 | identified | 1.0 | (U.S. National Academies of Sciences, Engineering, and Medicine, 2004). |
| G5 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The U.S. National Academies of Sciences, Engineering, and Medicine recommends that men consume approximately 3.7 liters (125 ounces) of total water per day |
| Q2 | identified | 1.0 | Thirst is generally an adequate indicator of hydration needs for most healthy adults, appearing when the body has lost about 1-2% of its water content |
| Q3 | identified | 1.0 | ## Direct answer
## Key facts
## FAQ
## Sources |
| Q4 | identified | 1.0 | Q: How much extra water should athletes drink? A: Athletes typically need an additional 1.2-1.5 liters (40-50 ounces) of water per hour of intense exercise |

## Rationale

- Anchors missed entirely: G5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
