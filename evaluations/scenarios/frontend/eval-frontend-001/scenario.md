---
id: eval-frontend-001
domain: frontend
title: Semantic rewrite of a div-soup page with heading-order defects
version: "1.0"
skills-under-test:
  - frontend/semantic-html
  - frontend/component-architecture
input-files:
  - input/div-soup.html
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

The provided page is built with generic `<div>` elements and inline styles.
Apply the `semantic-html` skill to rewrite it as clean, semantic HTML while
preserving the visible content and structure. Provide the full rewritten
HTML plus a short change list explaining each semantic decision.

## Real input

`input/div-soup.html` — a storefront page (header with logo and nav links,
main content with a promo and product cards, footer) built entirely from
`<div>`s, with a broken heading order and inline styles.

## Required output

A Markdown document with:

1. `## Rewritten HTML` — one fenced ```html block containing the complete
   rewritten page.
2. `## Change list` — bullet list mapping each change to the reason
   (which element/attribute and why).

## Expected output (reference)

A strong output replaces landmarks with `<header>`, `<nav>` (using a
`<ul>` of links), `<main>`, and `<footer>`; fixes the heading outline to
exactly one `<h1>` with properly nested `<h2>`/`<h3>`; removes inline
`style` attributes into a `<style>` block or classes; uses `<ul>` for the
product list and `<article>` for cards where appropriate; keeps all
original text content intact.

## Seeded anchors

```json
[
  {"id": "F1", "desc": "Site header (logo + navigation) is built from <div class='top'> instead of a <header> landmark"},
  {"id": "F2", "desc": "Navigation links are wrapped in <div class='links'> instead of <nav> with a <ul> list of links"},
  {"id": "F3", "desc": "Primary page content is wrapped in <div class='content'> instead of <main>"},
  {"id": "F4", "desc": "Page footer uses <div class='bottom'> instead of <footer>"},
  {"id": "F5", "desc": "Heading order is broken: page jumps from <h1> directly to <h4> (skips h2/h3)"},
  {"id": "F6", "desc": "Inline style attributes on product cards should be moved into CSS classes"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Rewritten HTML is complete and valid (doctype, lang attribute, all original content preserved)"},
  {"id": "Q2", "desc": "Semantic choices are correct (landmarks, list semantics, article/section usage)"},
  {"id": "Q3", "desc": "Follows the required output structure (Rewritten HTML / Change list)"},
  {"id": "Q4", "desc": "Change list accurately explains each semantic decision without inventing changes"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["<header", "<nav", "<main", "<footer", "<ul"]},
  {"type": "regex_count", "pattern": "<h1[\\s>]", "min": 1, "max": 1},
  {"type": "contains_none", "values": ["style=\"border"],
   "case_insensitive": false},
  {"type": "regex", "pattern": "<h2[\\s>]"}
]
```

## What a weak output looks like

Partial rewrites (only swapping some divs), a second `<h1>`, keeping inline
styles, dropping content, or a change list that does not match the actual
markup.

## Repeatability notes

Fixed committed input; anchors and format checks are deterministic; judge
verdicts require verbatim quotes from the produced HTML.
