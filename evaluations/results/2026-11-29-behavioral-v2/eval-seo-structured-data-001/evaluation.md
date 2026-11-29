# Evaluation record: eval-seo-structured-data-001

- **Scenario**: Repair invalid and incomplete JSON-LD on article, product and breadcrumb templates
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O6
- **Skills under test**: seo/structured-data
- **Executed (UTC)**: 2026-11-29T19:39:58Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['"@type": "Offer"']
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['"position": 1']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Missing required `offers` property containing Offer object |
| O2 | identified | 1.0 | `aggregateRating.ratingValue` (4.9) doesn't match visible page (4.6) |
| O3 | identified | 1.0 | datePublished and dateModified not in ISO 8601 format |
| O4 | identified | 1.0 | image uses relative URL (current: "/img/pour-over-guide.webp") |
| O5 | identified | 1.0 | Positions start at 0, should start at 1 |
| O6 (CRITICAL) | identified | 1.0 | Unescaped quotes in description (position 7-8: "sweet spot") |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The corrected JSON-LD blocks appear to be valid JSON with proper escaping and required properties for each type. |
| Q2 | identified | 1.0 | Changed to match visible rating | Truncated to match visible page title | Added as 4th item with position 4 |
| Q3 | identified | 1.0 | I used a single JSON-LD block with all entities rather than separate blocks. This approach better represents the relationship between the Product, its Offer, and BreadcrumbList |
| Q4 | identified | 1.0 | engines may choose not to display rich results even with valid markup. No snippet is guaranteed. Users should spot-check using the Rich Results Test. |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
