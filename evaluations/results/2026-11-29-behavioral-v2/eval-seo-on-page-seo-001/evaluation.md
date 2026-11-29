# Evaluation record: eval-seo-on-page-seo-001

- **Scenario**: On-page repair of a product page with duplicate titles, lazy hero and zero internal links
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: seo/on-page-seo
- **Executed (UTC)**: 2026-11-29T20:31:52Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] line_length_between: length=56, expected [50,60]
- [PASS] line_length_between: length=144, expected [120,155]
- [PASS] regex: Redirects: /standing-desks/rise-pro -> /equipment/rise-pro-desk (301
- [PASS] contains_all: all values present
- [PASS] regex_count: count=2, expected [0,3]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Title: Rise Pro Standing Desk | Adjustable Height Electric Desk |
| O2 | identified | 1.0 | Meta description: Experience the dual-motor standing desk that started it all. Quiet, wobble-free, and ships fully calibrated. |
| O3 (CRITICAL) | identified | 1.0 | Remove the duplicate H1 'Why the Rise Pro is different' and demote to H2 |
| O4 | identified | 1.0 | Hero image: Add alt='Rise Pro Electric Standing Desk with dual-motor frame', width='1200', height='800', lazy-load='no' (LCP image) |
| O5 | identified | 1.0 | Source pages and anchor text: - /collections/standing-desks: 'Rise Pro Electric Standing Desk' |
| O6 | identified | 1.0 | Black variant: Implement canonical tag on /equipment/rise-pro-desk-black pointing to /equipment/rise-pro-desk |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Title: Rise Pro Standing Desk | Adjustable Height Electric Desk |
| Q2 | identified | 1.0 | Redirects: /standing-desks/rise-pro -> /equipment/rise-pro-desk (301) |
| Q3 | identified | 1.0 | Hero image: Add alt='Rise Pro Electric Standing Desk with dual-motor frame', width='1200', height='800' |
| Q4 | identified | 1.0 | The corrected heading hierarchy should be: - <h1>Rise Pro Electric Standing Desk</h1> |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
