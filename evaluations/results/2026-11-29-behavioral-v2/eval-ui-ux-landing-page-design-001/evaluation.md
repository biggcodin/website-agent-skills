# Evaluation record: eval-ui-ux-landing-page-design-001

- **Scenario**: Restructure a demo-booking landing page with four competing CTAs, jargon features, and invented FAQ questions
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: ui-ux/landing-page-design
- **Executed (UTC)**: 2026-11-29T20:34:28Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.88 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [3,40]
- [PASS] regex_count: count=4, expected [2,40]
- [PASS] regex_count: count=3, expected [2,40]
- [PASS] word_count_between: words=69, expected [40,300]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Primary action: "Book a demo" (verbatim label to be repeated everywhere on the page) |
| O2 | identified | 1.0 | Newsletter signup → removed from conversion path (moved to footer as secondary action) |
| O3 (CRITICAL) | identified | 1.0 | Headline: "Schedule field service 3× faster" (9 words, outcome-focused) |
| O4 | partial | 0.5 | Testimonial template (to be sourced from real users): "Problem: [specific field service challenge] → Product: [how Fieldnote addressed it] → Result: [quantifiable improvement] — [Name], [Role], [Company]" |
| O5 | identified | 1.0 | FAQ rebuilt from top 5 objections: 1. "Does it work offline?" → Yes. Fieldnote syncs automatically when connection returns... |
| O6 | partial | 0.5 | Proof line: "Used by 214 field-service teams to dispatch 11,800+ technicians daily" (using verified stats) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Section resequence table with current order → recommended order and rationale per move |
| Q2 | identified | 1.0 | Feature tiles rewritten as "X so that Y": 1. "AI-driven scheduling so that you can dispatch technicians 3× faster without manual coordination" |
| Q3 | identified | 1.0 | Headline: "Schedule field service 3× faster" (9 words, outcome-focused) | Subheadline: "Fieldnote helps dispatch teams schedule 11,800+ technicians daily with AI-powered optimization" (19 words) |
| Q4 | identified | 1.0 | Measurement plan: Primary metric: Demo-request conversion rate (event: demo_booked) | Event names: cta_primary_click, demo_booked, demo_page_scroll |

## Rationale

- Anchors only partially addressed: O4, O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
