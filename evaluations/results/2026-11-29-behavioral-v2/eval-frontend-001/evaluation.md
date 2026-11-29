# Evaluation record: eval-frontend-001

- **Scenario**: Semantic rewrite of a div-soup page with heading-order defects
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: frontend/semantic-html, frontend/component-architecture
- **Executed (UTC)**: 2026-11-29T20:03:15Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.85 = 0.6*anchor 0.83 + 0.2*format 0.75 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=1, expected [1,1]
- [FAIL] contains_none: unknown check type: contains_none
- [PASS] regex: <h2>

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| F1 | identified | 1.0 | Wrapped the logo and navigation in a `<header>` element to properly define the page header |
| F2 | identified | 1.0 | Changed the navigation links to use `<nav>` with `aria-label` for accessibility and `<ul>` with `<li>` elements |
| F3 | identified | 1.0 | Converted the content area to `<main>` to indicate the primary content of the page |
| F4 | identified | 1.0 | Wrapped the footer content in a `<footer>` element to properly define the page footer |
| F5 | identified | 1.0 | Changed the subheading from `<h4>` to `<h2>` to maintain proper heading hierarchy (h1 → h2) |
| F6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Added `<!DOCTYPE html>`, `<html>`, `<head>`, and `<body>` elements to create a complete HTML document structure |
| Q2 | identified | 1.0 | Changed product containers from `<div>` to `<article>` as they represent self-contained content pieces |
| Q3 | identified | 1.0 | The output follows the required structure with '## Rewritten HTML' and '## Change list' sections |
| Q4 | identified | 1.0 | Change list accurately explains each semantic decision without inventing changes |

## Rationale

- Failed deterministic checks: contains_none (unknown check type: contains_none)
- Anchors missed entirely: F6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
