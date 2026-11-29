# Evaluation record: eval-frontend-001

- **Scenario**: Semantic rewrite of a div-soup page with heading-order defects
- **Domain**: frontend
- **Skills under test**: frontend/semantic-html, frontend/component-architecture
- **Executed (UTC)**: 2026-11-29T18:16:41Z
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
| F1 | identified | 1.0 | Wrapped the top section in a `<header>` element to establish a landmark region |
| F2 | identified | 1.0 | Wrapped navigation links in a `<nav>` element with `aria-label` for accessibility |
| F3 | identified | 1.0 | Wrapped the main content area in a `<main>` element to establish the primary content landmark |
| F4 | identified | 1.0 | Wrapped the footer content in a `<footer>` element to establish a landmark region |
| F5 | identified | 1.0 | Changed the h4 to h2 to maintain proper heading hierarchy (never skip down from h1 to h4) |
| F6 | missed | 0.0 | no corresponding passage found |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Added proper HTML5 document structure with `<!DOCTYPE>`, `<html>`, `<head>`, and `<body>` tags |
| Q2 | identified | 1.0 | Converted product containers to `<article>` elements as they represent self-contained content |
| Q3 | identified | 1.0 | ## Rewritten HTML
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ShopFast - Summer Sale</title>
</head>
<body>
  <header class="top">
    <div class="logo">ShopFast</div>
    <nav aria-label=" |
| Q4 | identified | 1.0 | Changed product headings from h4 to h3 to maintain proper heading hierarchy |

## Rationale

- Failed deterministic checks: contains_none (unknown check type: contains_none)
- Anchors missed entirely: F6.
