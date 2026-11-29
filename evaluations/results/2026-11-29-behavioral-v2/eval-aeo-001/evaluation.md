# Evaluation record: eval-aeo-001

- **Scenario**: Reformat an answer for featured-snippet eligibility
- **Domain**: aeo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: aeo/featured-snippets, aeo/aeo-content
- **Executed (UTC)**: 2026-11-29T19:33:56Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.62 = 0.6*anchor 0.50 + 0.2*format 0.75 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] word_count_between: words=60, expected [40,60]
- [PASS] regex_count: count=7, expected [5,7]
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| A1 | missed | 0.0 | no corresponding passage found |
| A2 | identified | 1.0 | 1. Choose the appropriate image format based on content type (JPEG for photographs, PNG for graphics with transparency, WebP for modern browsers). |
| A3 | missed | 0.0 | no corresponding passage found |
| A4 | identified | 1.0 | resize images to match their display dimensions using image editing software or online tools to avoid serving larger files than necessary. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | adjust compression quality to 70-85% for JPEGs or reduce color depth for PNGs to balance file size and visual quality. |
| Q2 | partial | 0.5 | Image compression is the process of reducing image file size while maintaining acceptable visual quality for web display. |
| Q3 | identified | 1.0 | ## Direct answer
## Steps
## Details |
| Q4 | identified | 1.0 | 1. Choose the appropriate image format based on content type (JPEG for photographs, PNG for graphics with transparency, WebP for modern browsers). |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Anchors missed entirely: A1, A3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
