# Evaluation record: eval-aeo-001

- **Scenario**: Reformat an answer for featured-snippet eligibility
- **Domain**: aeo
- **Skills under test**: aeo/featured-snippets, aeo/aeo-content
- **Executed (UTC)**: 2026-11-29T18:15:34Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.80 = 0.6*anchor 0.75 + 0.2*format 0.75 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] word_count_between: words=53, expected [40,60]
- [PASS] regex_count: count=7, expected [5,7]
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| A1 | identified | 1.0 | Image compression is the process of reducing file size while maintaining acceptable visual quality. To compress images for the web, choose the right format |
| A2 | identified | 1.0 | ## Steps
1. Choose the appropriate image format based on content type (JPEG for photographs, PNG for graphics with transparency, WebP for modern browsers). |
| A3 | missed | 0.0 | no corresponding passage found |
| A4 | identified | 1.0 | resize images to match their display dimensions using an image editor or online tool to avoid serving larger files than necessary |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Adjust quality/compression settings to 70-85% for JPEGs or use lossless compression for PNGs to balance file size and visual quality. |
| Q2 | identified | 1.0 | Image compression is the process of reducing file size while maintaining acceptable visual quality. To compress images for the web, choose the right format |
| Q3 | identified | 1.0 | ## Direct answer
## Steps
## Details |
| Q4 | identified | 1.0 | 1. Choose the appropriate image format based on content type 2. Resize images to match their display dimensions 3. Adjust quality/compression settings |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Anchors missed entirely: A3.
