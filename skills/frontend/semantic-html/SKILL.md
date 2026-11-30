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
- axe-core or similar linter available for the verification step.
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
