---
id: eval-accessibility-accessible-html-001
domain: accessibility
title: Convert a div-soup article template to semantic landmarks, headings and tables
version: "2.0"
skills-under-test:
  - accessibility/accessible-html
input-files:
  - input/article-page.html
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

The article template below renders fine visually but fails every
structure-level check: a screen reader rotor shows no landmarks, the
heading list is nonsense, the pacing table is unreadable in table
navigation, and the metadata is wrong. Using the accessible-html skill,
produce the semantic rewrite of the whole template: landmark plan, the
corrected HTML, the verified heading outline, and the link/table/metadata
fixes — the structural half of a WCAG 2.2 AA pass (SC 1.3.1, 2.4.1, 2.4.2,
3.1.1).

## Real input

`input/article-page.html` — a winter-running article page (~75 lines) built
entirely from div wrappers (`page-header`, `top-nav`, `content`, `results`,
`sidebar`, `footer`) with no landmarks and no skip link; three `<h1>`
elements on one page (article title, "Related products", "Free shipping
over $50") and an h2→h4 skip inside the article; the "More pacing guides"
list rendered as `div.result-row` items with CSS bullets
(`.result-row::before { content: "•" }`); a pace-stats table with no
`<caption>` and every header cell marked `<td class="head">`; a footer
layout `<table>` used purely for spacing; link text "click here" and a bare
URL; a `#comments` anchor target that is a plain div; `<html>` with no
`lang`; and a generic `<title>Home</title>`.

## Required output

A Markdown document with exactly these four sections, in this order:

1. `## Landmark plan` — a mapping list: each div wrapper and its semantic
   replacement (`header`, `nav`, `main`, `aside`, `footer`), the skip link
   as the first focusable element targeting `#main-content`, and an
   `aria-label` for each nav. Do not restate implicit landmark roles.
2. `## Corrected template` — one fenced ```html block of the full corrected
   page with double-quoted attributes: exactly one h1, no skipped heading
   levels, `ul`/`li` for the pacing guides, `<caption>` plus
   `th scope="col"` and `th scope="row"` in the pace table, the footer
   layout table replaced by CSS grid, descriptive link text that keeps the
   visible words (Label in Name), a focusable `#comments` target
   (`tabindex="-1"`), `<html lang="en">`, and a unique front-loaded
   `<title>`.
3. `## Heading outline` — the verified outline, one heading per line in the
   form `H1 | text`, `H2 | text`, `H4 | text` (use the corrected level),
   proving one h1 and no skips.
4. `## Link, table & metadata fixes` — bullets for each link-text rewrite
   (making sense out of context), the table caption wording, and the
   lang/title choice.

Keep the whole document under 900 words.

## Expected output (reference)

A strong output maps divs to exactly one banner, one main, one contentinfo
(plus named nav/aside where warranted), adds the skip link, demotes the two
stray h1s to h2/h3 so the outline is linear with no skips, converts the CSS
bullet list to ul/li, gives the table a caption plus scoped th on both
axes, swaps the footer layout table for CSS grid, rewrites "click here"
into a purpose-bearing label and the bare URL into a titled download link,
makes #comments focusable with tabindex="-1", sets lang="en" and a
front-loaded unique title like "10 winter running tips — Example Shop".

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Zero landmarks: the page is wrapped in div.page-header / div.top-nav / div.content / div.sidebar / div.footer with no header/main/nav/aside/footer and no skip link"},
  {"id": "O2", "desc": "Three <h1> elements on one page ('10 winter running tips…', 'Related products', 'Free shipping over $50') and an h2-to-h4 level skip: 'Gloves and headband picks' follows 'Layer up, not out'"},
  {"id": "O3", "desc": "'More pacing guides' renders three div.result-row items with CSS bullets (.result-row::before { content: \"•\" }) instead of a ul/li list"},
  {"id": "O4", "desc": "The pace table has no <caption> and every header cell is <td class=\"head\"> — column and row headers are unscoped td, invisible to table navigation"},
  {"id": "O5", "desc": "The footer's About/Careers/Legal columns sit in a three-cell <table class=\"footer-table\"> used purely for spacing"},
  {"id": "O6", "desc": "Link text 'click here' and a bare https://cdn.example.com/coach-bios.html URL; the #comments target is a plain div that cannot receive focus; <html> carries no lang attribute; <title>Home</title> is generic"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Corrected template is complete, valid HTML that preserves all original content (article text, table data, links, comments block) with nothing invented or dropped"},
  {"id": "Q2", "desc": "Heading outline matches the corrected template exactly: one h1, strictly increasing levels, and it is printed in the required H-level format"},
  {"id": "Q3", "desc": "Landmark choices follow the div-vs-section guidance: exactly one banner/main/contentinfo, distinct nav names, no restated implicit roles, no gratuitous landmarks"},
  {"id": "Q4", "desc": "Link rewrites keep the visible words inside the accessible name (Label in Name) and make sense out of context; table fixes add caption plus scoped headers on both axes"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["<main", "<caption", "scope=\"col\"", "scope=\"row\"", "lang=\"en\""], "critical": true},
  {"type": "regex_count", "pattern": "<h1", "min": 1, "max": 4, "case_insensitive": false},
  {"type": "contains_all", "values": ["tabindex=\"-1\"", "Skip to main content"]},
  {"type": "regex_count", "pattern": "click here", "min": 0, "max": 2, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Heading outline([\\s\\S]*?)(?=\\n## |\\Z)", "min": 8, "max": 120}
]
```

## What a weak output looks like

Wrapping everything in sections and articles "for semantics", demoting the
article h1 and keeping the sidebar one, keeping td-with-class headers in
the table, a heading outline that doesn't match the emitted template, or
rewriting "click here" as "Learn more" (still meaningless out of context).

## Repeatability notes

Fixed committed template; six planted structural defects with exact quoted
strings; the one-h1 count, scoped-header and lang checks are deterministic;
anchors are verifiable by verbatim quotes from the input.
