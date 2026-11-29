# Evaluation record: eval-accessibility-accessible-html-001

- **Scenario**: Convert a div-soup article template to semantic landmarks, headings and tables
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: accessibility/accessible-html
- **Executed (UTC)**: 2026-11-29T19:33:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [1,4]
- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [0,2]
- [PASS] word_count_between: words=46, expected [8,120]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Skip link: `<a class="skip-link" href="#main-content">Skip to main content</a>` as first element in body |
| O2 (CRITICAL) | identified | 1.0 | H1 | 10 winter running tips from our coaches
H2 | Layer up, not out
H3 | Gloves and headband picks
H2 | See your pace, not the weather |
| O3 | identified | 1.0 | `.results` → `<aside aria-label="More pacing guides">` |
| O4 | identified | 1.0 | Table caption: "Monthly pace statistics for winter running" |
| O5 | identified | 1.0 | Footer table: Replaced with CSS grid layout, removing table structure for layout purposes |
| O6 | identified | 1.0 | Link 2: URL → "Read our coaches' biographies" |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Corrected template is complete, valid HTML that preserves all original content (article text, table data, links, comments block) |
| Q2 | identified | 1.0 | H1 | 10 winter running tips from our coaches
H2 | Layer up, not out
H3 | Gloves and headband picks
H2 | See your pace, not the weather |
| Q3 | partial | 0.5 | Corrected template is complete, valid HTML that preserves all original content |
| Q4 | identified | 1.0 | Link 1: "click here" → "Download the winter running methodology (PDF)" with `download` attribute |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
