# Evaluation record: eval-seo-001

- **Scenario**: On-page optimization of a weak blog draft with keyword stuffing
- **Domain**: seo
- **Skills under test**: seo/on-page-seo, seo/content-optimization
- **Executed (UTC)**: 2026-11-29T18:17:43Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.86 = 0.6*anchor 0.90 + 0.2*format 0.60 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [FAIL] line_length_between: length=39, expected [50,60]
- [FAIL] line_length_between: length=129, expected [140,160]
- [PASS] regex_count: count=1, expected [1,1]
- [PASS] regex_count: count=3, expected [2,8]
- [PASS] regex_count: count=0, expected [0,2]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Title: Finding the Right Running Shoes | Guide |
| O2 | identified | 1.0 | Meta description: Expert advice on choosing running shoes based on your needs. |
| O3 | identified | 1.0 | ## Understanding Your Running Needs |
| O4 | identified | 1.0 | The exact phrase 'best running shoes' appears 7 times in 190 words |
| O5 | partial | 0.5 | As someone who has been in the running gear business for eleven years |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | All factual claims from the original draft are preserved in the revision |
| Q2 | identified | 1.0 | Understanding your running habits is crucial to making the right choice. |
| Q3 | identified | 1.0 | Title: Finding the Right Running Shoes | Guide |
| Q4 | identified | 1.0 | Meta description: Expert advice on choosing running shoes based on your needs. |

## Rationale

- Failed deterministic checks: line_length_between (length=39, expected [50,60]); line_length_between (length=129, expected [140,160])
- Anchors only partially addressed: O5.
