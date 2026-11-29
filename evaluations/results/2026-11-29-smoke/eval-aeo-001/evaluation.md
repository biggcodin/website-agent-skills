# Evaluation record: eval-aeo-001

- **Scenario**: Reformat an answer for featured-snippet eligibility
- **Domain**: aeo
- **Skills under test**: aeo/featured-snippets, aeo/aeo-content
- **Executed (UTC)**: 2026-11-29T18:15:01Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.73 = 0.6*anchor 0.62 + 0.2*format 0.75 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] word_count_between: words=58, expected [40,60]
- [PASS] regex_count: count=7, expected [5,7]
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| A1 | identified | 1.0 | Image compression is the process of reducing image file size while maintaining acceptable visual quality for web display. |
| A2 | identified | 1.0 | 1. Choose the appropriate image format based on your content needs... |
| A3 | missed | 0.0 | The draft rambles with background before any actionable content |
| A4 | partial | 0.5 | Resize your images to the exact dimensions they'll be displayed at on your website |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | JPEG for photographs, PNG for graphics with transparency, WebP for modern browsers |
| Q2 | identified | 1.0 | Image compression is the process of reducing image file size while maintaining acceptable visual quality for web display. |
| Q3 | identified | 1.0 | ## Direct answer
## Steps
## Details |
| Q4 | identified | 1.0 | 1. Choose the appropriate image format based on your content needs... |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Anchors missed entirely: A3.
- Anchors only partially addressed: A4.
