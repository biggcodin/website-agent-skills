# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/semantic-html
```markdown
---
name: semantic-html
description: >-
  Chooses correct HTML elements: document outline, landmarks, heading
  hierarchy, buttons vs links, lists, tables, figures, and form semantics.
  Use when writing or reviewing markup, fixing div soup or fake buttons, or
  improving accessibility and SEO of page structure.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: html, semantics, accessibility, seo, landmarks
  related: css-engineering, frontend-testing, component-architecture
---

# Semantic HTML

## Purpose

Produce markup whose element choice is defensible: every interactive element
announces correctly to assistive tech, every landmark is unique and purposeful,
headings form a navigable outline, and crawlers receive structure they can
rank. Output is corrected HTML plus a review list of remaining violations.

## When to use

- Writing new page or component markup.
- Reviewing HTML for accessibility/SEO structure issues.
- Fixing "div soup", fake buttons, or heading-order warnings from linters.
- Converting visual-only markup into element-correct markup.

## When not to use

- ARIA for custom widgets with no native equivalent — read
  `../../../standards/accessibility-standards.md` first, then apply; this skill
  covers the native-element subset.
- Visual styling decisions (use `css-engineering`).
- Meta tags, canonical URLs, structured data (use the SEO domain skills).

## Prerequisites

- Rendered DOM access (not just source — JS-generated markup counts).
-axe-core or similar linter available for the verification step.
- Known page purpose per landmark (which region is "main", which is nav).

## Procedure

1. **Build the landmark skeleton first.** One `<header>`, one `<nav>` per
   distinct menu, one `<main>` (never nested, always exactly one per page),
   `<aside>` for tangential content, `<footer>`. Add `aria-label` when a page
   has 2+ of the same landmark (`<nav aria-label="Footer">`).
2. **Fix the outline.** Exactly one `<h1>`. Heading levels never skip down
   (h2 → h4) although skipping up (h4 → h2) is legal. Sections without visible
   headings use `aria-labelledby` to an existing heading rather than new text.
3. **Classify every interactive element** using the table below. The single
   most common violation: click handlers on `<div>`/`<span>`.
4. **Restore native list/table/figure semantics**: `<ul>/<ol>` only for real
   lists (not for layout grids), `<table>` only for tabular data with
   `<th scope>`, `<figure>/<figcaption>` for self-contained media references.
5. **Mark up forms semantically**: every input has a programmatic
   `<label for>` (placeholder is not a label); group related controls with
   `<fieldset>/<legend>`; set `type` per input (`email`, `tel`, `number`) and
   wire `<label>` error messages with `aria-describedby`.
6. **Replace anti-patterns** found by grep: `<div onclick=` → button or link;
   `<a href="#">` that never navigates → `<button>`; `<div role="button">`
   without keyboard handler → `<button>`; `<b>/<i>` for emphasis →
   `<strong>/<em>`.
7. **Re-run the outline** in the browser accessibility tree (DevTools →
   Accessibility panel) and confirm landmarks/heading tree match intent.

Element choice table (Step 3):

| Behavior | Correct element | Wrong pattern to replace |
|----------|-----------------|--------------------------|
| Navigates to a URL (even SPA route) | `<a href="…">` | `<button onClick={navigate}>` |
| Triggers an action in place (submit, toggle, dialog) | `<button>` (type: `button|submit|reset`) | `<a href="#">`, `<div onclick>` |
| Text selection or copy target | plain text, not interactive | `<button>` around copy-only text |
| Opens new tab to external site | `<a href target=_blank rel="noopener">` | JS `window.open` on click |

## Decision guidance

| Situation | Action |
|-----------|--------|
| Card is fully clickable and contains a link | Stretch `<a>` over card; keep inner text real elements |
| Icon-only control | `<button aria-label="Close">` with SVG `aria-hidden` |
| Progress/status of an async task | `<progress>`, `<output>`, or `role="status"` region |
| Collapsible section | `<details>/<summary>` unless animated accordion needs ARIA |
| Data grid with sortable columns | `<table>` + `<th aria-sort>`; not ARIA grid unless selection model required |
| Decorative image | `<img alt="">`; content image gets descriptive alt |
| List built only for flexbox layout | Replace with CSS grid on plain `<div>`s |

## Verification

- `npx axe` (or axe DevTools) reports zero `button-name`, `landmark-unique`,
  `heading-order`, `label` violations on every touched page.
- Accessibility tree shows exactly one `main`; heading levels are monotonic.
- `grep -nE '<div[^>]*onclick|<a[^>]*href="#["]'` over the source returns no
  interactive-element hits.
- Keyboard pass: every control reachable with Tab, `Enter`/`Space` activates
  buttons, focus outline visible (see accessibility standards).
- HTML validator (W3C) passes without duplicate IDs or invalid nesting
  (`<div>` inside `<p>`, interactive inside interactive).

## Failure handling

- Native element cannot express the widget (e.g. combobox): fall back to ARIA
  pattern from the accessibility standards and note the exception.
- Design requires non-visual heading placement: keep the semantic heading and
  hide it visually with a visually-hidden utility class — never delete it.
- Legacy template engine cannot emit `<main>` everywhere: use
  `role="main"` on the wrapper and log a migration task.
- Ambiguous classification (action that also navigates): navigation wins →
  use `<a>`; in-place state change wins → `<button>`.

## Limitations

- Does not cover ARIA widget patterns in depth (combobox, tree, grid roles).
- SEO benefit is indirect: semantics improve crawlability but rankings depend
  on the SEO domain skills.
- Grep-based anti-pattern detection misses runtime-injected handlers.

## Completion criteria

- Landmark skeleton, single h1, monotonic headings on every touched page.
- Zero fake buttons/links; every input labeled; tables have scoped headers.
- axe audit clean on the affected routes; keyboard pass recorded.

```

## Task
Audit and correct `input/landing-page.html`, the template served for the storefront's `/` route. Applying the semantic-html skill, produce the violation list with the exact constructs and the corrected markup: landmark skeleton, monotonic heading outline, real buttons and links, labeled form controls, and restored list/table semantics — ready for the axe/keyboard verification pass.

## Input

### File: input/landing-page.html
```
<!doctype html>
<!-- src/pages/landing.html — template served for / -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Acme — Inventory tools for small warehouses</title>
  <link rel="stylesheet" href="/assets/main.css">
</head>
<body>
  <div class="page-header">
    <img src="/assets/logo.png" height="40">
    <div class="menu">
      <a href="/product">Product</a>
      <a href="/pricing">Pricing</a>
      <a href="/docs">Docs</a>
      <div class="menu-toggle" onclick="toggleMenu()">Menu</div>
    </div>
    <div class="banner-close" onclick="closeBanner()">✕</div>
  </div>

  <div class="content">
    <h1>Run your warehouse without the spreadsheet chaos</h1>
    <p>Acme tracks every pallet, bin and pick list in one place.</p>

    <h4>Plan benefits</h4>
    <ul class="layout-grid">
      <li class="tile"><img src="/assets/tile-scan.png"><p>Scan</p></li>
      <li class="tile"><img src="/assets/tile-sync.png"><p>Sync</p></li>
      <li class="tile"><img src="/assets/tile-report.png"><p>Report</p></li>
    </ul>

    <h4>What customers say</h4>
    <p><b>“We cut picking errors by 40% in the first month.”</b></p>

    <table class="plans">
      <tr><td></td><td>Starter</td><td>Growth</td></tr>
      <tr><td>Price</td><td>$19/mo</td><td>$49/mo</td></tr>
      <tr><td>Seats</td><td>3</td><td>15</td></tr>
    </table>

    <div class="signup">
      <input type="text" placeholder="Email address">
      <input type="text" placeholder="Phone number">
      <div role="button" tabindex="0" class="cta">Start free trial</div>
      <a href="#" onclick="showPlanDetails()">Show plan details</a>
    </div>
  </div>

  <div class="page-footer">
    <p>© 2026 Acme Inc.</p>
  </div>
  <script src="/assets/landing.js"></script>
</body>
</html>

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Violations` — one entry per planted defect: the exact construct, why it fails (announce/outline/keyboard/SEO), and the correct element per the skill's element-choice table.
- `## Corrected markup` — one fenced ```html block: landmark skeleton (`<header>`, one `<nav>`, exactly one `<main>`, `<footer>`), single `<h1>` with monotonic heading levels, real `<button>`s (icon-only controls with `aria-label`), `<a href>` only where navigation actually happens, programmatic `<label for>` on every input with correct `type`, list semantics removed from the layout grid, and `<th scope="col">` on the plans table.
- `## Remaining risks` — what still needs a runtime pass (axe rules to re-run, the keyboard Tab/Enter/Space pass) and anything the static markup cannot prove.

