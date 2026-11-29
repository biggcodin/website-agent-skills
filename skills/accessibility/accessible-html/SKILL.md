---
name: accessible-html
description: >-
  Builds and audits the semantic HTML layer of a page: landmarks, heading
  hierarchy, lists, data tables with scoped headers, figure/figcaption,
  descriptive links, same-page anchors, the lang attribute, and page titles.
  Use when writing page templates, replacing div soup with semantics, or
  fixing Info-and-Relationships (WCAG 1.3.1) findings.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: semantic-html, landmarks, headings, tables, links, structure
  related: wcag-audit, accessible-forms, keyboard-screen-reader
---

# Semantic HTML Structure

Ensures page structure is conveyed by markup rather than visual styling, so
assistive technology can navigate it and search engines can parse it. Covers
landmarks, headings, lists, data tables, figures, links, `lang`, and the page
title — the structural half of a WCAG 2.2 AA conformance pass (SC 1.3.1,
2.4.1, 2.4.2, 2.4.6, 3.1.1).

## When to use

- Authoring or reviewing any new page template or static layout.
- axe reports 1.3.1 issues: missing list markup, table headers, or structure.
- Converting a div-based layout to real semantics.
- Any structural a11y/SEO review — the two overlap heavily here.

## When not to use

- Interactive widget behavior (roles, keyboard): accessible-components.
- Form fields and error flows: accessible-forms.
- Contrast, focus visibility, or screen reader output: keyboard-screen-reader.
- Full conformance verdict: wcag-audit orchestrates the whole audit.

## Prerequisites

- Template/source files for the page, or a running app for DOM checks.
- Node 18+ for the axe CLI.
- DevTools (Accessibility pane or SR rotor) to confirm the result.

## Procedure

1. Baseline scan the page:

   ```bash
   npx axe http://localhost:3000 --tags wcag2a,wcag2aa,best-practice --exit
   ```

2. Landmarks: exactly one `<header>` (banner), one `<main>`, one
   `<footer>` (contentinfo) per page; every `<nav>` gets an `aria-label`
   when there is more than one. Roles are implicit — do not restate them.

   ```html
   <body>
     <a class="skip-link" href="#main-content">Skip to main content</a>
     <header>…</header>
     <nav aria-label="Primary">…</nav>
     <main id="main-content">…</main>
     <aside aria-label="Related articles">…</aside>
     <footer>…</footer>
   </body>
   ```

3. Headings: exactly one `<h1>`; never skip a level (h2 before h3); heading
   text describes the section below it. Print the outline to verify:

   ```js
   copy([...document.querySelectorAll('h1,h2,h3,h4,h5,h6')]
     .map(h => `${h.tagName}: ${h.textContent.trim().slice(0, 60)}`)
     .join('\n'));
   ```

4. Lists: use `<ul>`/`<ol>`/`<li>` for any repeated set of items — including
   nav menus and search results. Bullet icons via CSS on `<div>`s fail 1.3.1.
5. Data tables: give each a `<caption>`, mark headers `<th scope="col">` or
   `<th scope="row">`. Layout tables are banned — replace with CSS grid.
   Two-level headers use `scope` on both axes.

   ```html
   <table>
     <caption>Q3 revenue by region (USD)</caption>
     <thead>
       <tr><th scope="col">Region</th><th scope="col">Revenue</th></tr>
     </thead>
     <tbody>
       <tr><th scope="row">EMEA</th><td>1.2</td></tr>
       <tr><th scope="row">APAC</th><td>0.9</td></tr>
     </tbody>
   </table>
   ```

6. Figures: wrap self-contained media in `<figure>` with `<figcaption>`; the
   alt text states the takeaway, the caption states the context.
7. Links: text that makes sense out of context — "Download the 2025 report
   (PDF, 2 MB)", never "click here" or a bare URL. Keep the visible text
   inside the accessible name (SC 2.5.3 Label in Name); add `aria-label`
   only when visible text alone is insufficient, and never make it conflict.
8. Same-page anchors: give the target an `id`; add `tabindex="-1"` when the
   target must receive focus after clicking.

   ```html
   <a href="#pricing">View pricing</a>
   <section id="pricing" tabindex="-1" aria-labelledby="pricing-h">
     <h2 id="pricing-h">Pricing</h2>
   </section>
   ```

9. Language and title: `<html lang="en">` matches the actual page language;
   the `<title>` is unique and front-loaded: "Checkout — Example Shop".
10. Re-run the step 1 scan; re-print the heading outline and compare.

## Decision guidance

| Situation | Action |
|-----------|--------|
| `<div>` vs `<section>` | Plain div unless it deserves a landmark with an accessible name |
| Several `<h1>` blocks (one per widget) | Avoid; one h1 per page, demote the rest |
| Table used for spacing | Replace with CSS grid/flexbox |
| Icon-only link | `aria-label` on the link; mark the icon `aria-hidden="true"` |
| `<article>` vs `<section>` | article = independently syndicatable; else section/div |
| Logo in header | `<a href="/">` wrapping an image with `alt="Example Shop home"` |

## Verification

- `npx axe http://localhost:3000 --tags wcag2a,wcag2aa,best-practice --exit`
  exits 0.
- Heading outline shows one h1 and no level skips; paste it into the PR.
- Landmarks shown in the SR rotor / DevTools Accessibility pane match the
  intended set, and every nav has a distinct name.
- Every `<img>` has `alt` (decorative images have `alt=""`).
- Clicking the skip link visibly moves focus to `<main>`.

## Failure handling

- Legacy div soup: fix the spine first (main, h1, nav labels), then convert
  one template at a time; do not rewrite everything in one PR.
- CMS forbids markup edits: fix at the template/theme level, not per entry.
- Anchor click moves visually but the SR cursor stays: add `tabindex="-1"`
  to the target so it can receive focus.

## Limitations

- Good semantics does not make a widget operable — roles, states, and
  keyboard behavior live in accessible-components.
- Does not address contrast, forms, or dynamic announcements.
- Implicit landmark mapping differs subtly on older screen readers; verify
  on at least one real screen reader before claiming done.

## Completion criteria

- [ ] One banner/main/contentinfo per page; navs distinct and named.
- [ ] One h1; heading outline has no skips and is pasted as evidence.
- [ ] Data tables have caption + scoped th; zero layout tables.
- [ ] All link text meaningful out of context; Label in Name holds.
- [ ] `html[lang]` matches content; unique front-loaded `<title>`.
- [ ] axe best-practice scan exits 0 on the finished template.

## References

- ../../../standards/accessibility-standards.md — repo structure rules.
- ../../../references/wcag-2-2-quick-reference.md — SC 1.3.1, 2.4.1, 2.4.2, 3.1.1.
