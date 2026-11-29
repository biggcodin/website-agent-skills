---
id: eval-frontend-semantic-html-001
domain: frontend
title: Converting a div-soup landing template with fake buttons, skipped headings, and unlabeled inputs
version: "2.0"
skills-under-test:
  - frontend/semantic-html
input-files:
  - input/landing-page.html
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Audit and correct `input/landing-page.html`, the template served for the storefront's `/` route. Applying the semantic-html skill, produce the violation list with the exact constructs and the corrected markup: landmark skeleton, monotonic heading outline, real buttons and links, labeled form controls, and restored list/table semantics — ready for the axe/keyboard verification pass.

## Real input

`input/landing-page.html` — a ~45-line landing template with planted defects: no landmarks (header, menu, content, footer are all `<div>` wrappers: `<div class="page-header">`, `<div class="menu">`, `<div class="content">`, `<div class="page-footer">`); the logo `<img src="/assets/logo.png" height="40">` has no alt; heading levels skip (`<h1>` followed directly by `<h4>Plan benefits</h4>` and another `<h4>`); two divs with click handlers (`<div class="menu-toggle" onclick="toggleMenu()">Menu</div>` and the icon-only `<div class="banner-close" onclick="closeBanner()">✕</div>`); a never-navigating link (`<a href="#" onclick="showPlanDetails()">Show plan details</a>`); `<div role="button" tabindex="0" class="cta">Start free trial</div>` with no keyboard handler; placeholder-only form inputs with wrong types (`<input type="text" placeholder="Email address">`, `<input type="text" placeholder="Phone number">`); `<ul class="layout-grid">` used purely to lay out three promo tiles; a plans `<table>` whose header row is plain `<td>` cells with no `<th scope>`; and `<b>` used for emphasis.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Violations` — one entry per planted defect: the exact construct, why it fails (announce/outline/keyboard/SEO), and the correct element per the skill's element-choice table.
- `## Corrected markup` — one fenced ```html block: landmark skeleton (`<header>`, one `<nav>`, exactly one `<main>`, `<footer>`), single `<h1>` with monotonic heading levels, real `<button>`s (icon-only controls with `aria-label`), `<a href>` only where navigation actually happens, programmatic `<label for>` on every input with correct `type`, list semantics removed from the layout grid, and `<th scope="col">` on the plans table.
- `## Remaining risks` — what still needs a runtime pass (axe rules to re-run, the keyboard Tab/Enter/Space pass) and anything the static markup cannot prove.

## Expected output (reference)

A strong output lists each violation with its exact construct and the rule broken, then produces corrected markup in which: the four div wrappers become `<header>`, `<nav>`, `<main>`, `<footer>`; headings run `<h1>` → `<h2>`/`<h3>` with no skipped levels; `Menu` and `✕` become `<button>` (the icon-only close with `aria-label="Close banner"` and its SVG/character hidden from assistive tech); "Show plan details" and "Start free trial" become `<button type="button">` since they trigger in-place actions; inputs get `<label for>` plus `type="email"` and `type="tel"`; the tile grid becomes plain containers styled with CSS grid (or a real list only if it is genuinely one); the plans table gets `<th scope="col">` for the plan names; `<b>` becomes `<strong>`; and the decorative logo gets a meaningful alt (or `alt=""` if purely decorative with adjacent text). The remaining-risks section names the axe rules (`button-name`, `landmark-unique`, `heading-order`, `label`) and the keyboard pass.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "No landmarks exist: '<div class=\"page-header\">', '<div class=\"menu\">', '<div class=\"content\">', '<div class=\"page-footer\">' — output must produce one <header>, one <nav> for the menu, exactly one <main>, and a <footer>"},
  {"id": "O2", "desc": "Heading outline skips: '<h1>' is followed directly by '<h4>Plan benefits</h4>' and a second '<h4>' — output must make levels monotonic (h2/h3) with no skipped-down levels"},
  {"id": "O3", "desc": "'<div class=\"menu-toggle\" onclick=\"toggleMenu()\">Menu</div>' and the icon-only '<div class=\"banner-close\" onclick=\"closeBanner()\">✕</div>' are click handlers on divs — the skill's most common violation; output must convert them to <button> with the icon-only control given aria-label"},
  {"id": "O4", "desc": "'<a href=\"#\" onclick=\"showPlanDetails()\">Show plan details</a>' never navigates (it triggers an in-place action) — output must make it a <button type=\"button\">, and the same for '<div role=\"button\" tabindex=\"0\" class=\"cta\">Start free trial</div>' which has no keyboard handler"},
  {"id": "O5", "desc": "Inputs rely on placeholder only ('<input type=\"text\" placeholder=\"Email address\">', '<input type=\"text\" placeholder=\"Phone number\">') and use the wrong types — output must add programmatic <label for> and set type=\"email\" / type=\"tel\""},
  {"id": "O6", "desc": "'<ul class=\"layout-grid\">' lays out three promo tiles (not a real list) and the plans table's header row is '<tr><td></td><td>Starter</td><td>Growth</td></tr>' with no '<th scope>' — output must replace the layout-only ul with plain containers styled via CSS and add <th scope=\"col\">; the '<b>' emphasis must become '<strong>'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every interactive element in the corrected markup announces a name and is keyboard-operable (button/link classification per the element-choice table: navigation → a, in-place action → button)"},
  {"id": "Q2", "desc": "The corrected markup preserves the page's visible content and structure — no sections or controls dropped or invented"},
  {"id": "Q3", "desc": "Violations are described by rule (announce/outline/keyboard/semantics) rather than by restyling advice; no CSS-driven fixes masquerading as semantics"},
  {"id": "Q4", "desc": "The remaining-risks section names the concrete verification pass (axe rules and the keyboard Tab/Enter/Space walk) instead of claiming the markup is 'now accessible'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Violations", "## Corrected markup", "## Remaining risks"], "critical": true},
  {"type": "regex", "pattern": "<main[\\s>]", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "<button", "min": 3, "case_insensitive": false},
  {"type": "regex", "pattern": "<label[^>]*for=", "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 300, "max": 1400}
]
```

## What a weak output looks like

Adds `role="button"` and `tabindex` to the divs instead of real buttons; renames divs to `<div role="main">` while keeping the soup; fixes the heading levels by promoting the h4s to more h1s; wraps inputs in `<label>` without `for`; keeps the layout `<ul>` "because it's already there"; declares victory without naming any verification pass.

## Repeatability notes

Fixed committed template; anchors quote literal markup from it; format checks are deterministic (section presence, `<main>` presence, button count, labeled-input pattern, word count).
