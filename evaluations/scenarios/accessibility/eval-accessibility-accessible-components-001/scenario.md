---
id: eval-accessibility-accessible-components-001
domain: accessibility
title: Fix six ARIA and name/role/value bugs in a product page widget set
version: "2.0"
skills-under-test:
  - accessibility/accessible-components
input-files:
  - input/widget-markup.html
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

The product page widget fragment below ships with known accessibility bugs:
a screen reader announces the wrong role or nothing at all on several
controls, and one widget state is invisible to assistive technology. Using
the accessible-components skill, diagnose each widget in name/role/value
terms, produce corrected markup that follows the first rule of ARIA (native
elements before ARIA) and the canonical widget patterns, and give the
keyboard map for the composite widget. Leave correct markup correct.

## Real input

`input/widget-markup.html` — a product page fragment (~65 lines) with six
widgets and their interaction intent in HTML comments: a primary navigation
that wrongly uses menu semantics (`ul role="menu"` with `role="menuitem"`
links), an icon-only search button with no accessible name, a promo link
carrying `role="presentation"`, a wishlist control built as a div with
`role="button"` and `tabindex="0"`, a shipping disclosure built as
`div.dropdown-toggle` with an onclick and no `aria-expanded`/`aria-controls`
(panel always rendered, no `hidden`), and product tabs implemented as three
plain buttons carrying `aria-selected` with no tab/tabpanel roles and no
roving tabindex. The size-selector fieldset is already correct and must
survive untouched.

## Required output

A Markdown document with exactly these four sections, in this order:

1. `## Diagnosis` — one entry per widget (navigation, search button, promo
   link, wishlist, disclosure, tabs) naming what a screen reader currently
   gets wrong in name/role/value terms and which rule it breaks (first rule
   of ARIA, programmatic state, presentation on a focusable element, menu
   pattern on navigation). The size selector must be listed with the verdict
   "no change needed".
2. `## Corrected markup` — one fenced ```html block per fixed widget, using
   double-quoted attributes: the nav as a plain `<nav>` list of links, a
   real search `<button>` with `aria-label`, the promo link restored to a
   plain link, the wishlist as a native `<button>`, the disclosure as a
   `<button>` with `aria-expanded` + `aria-controls` and a panel toggled
   with the `hidden` attribute, and the tabs as `role="tab"` /
   `role="tabpanel"` with roving tabindex (active tab `tabindex="0"`,
   inactive tabs `tabindex="-1"`) and `aria-controls` wiring.
3. `## Keyboard map` — the exact keys for the tabs widget (Tab/Shift+Tab in
   and out exactly once, Left/Right to move between tabs, Home/End), the
   disclosure toggle (Enter/Space), and a note that exactly one tab stop
   exists per composite widget.
4. `## Removed or avoided ARIA` — a bullet list of every ARIA attribute the
   fix removes or declines to add, each with a one-line reason.

Keep the whole document under 800 words.

## Expected output (reference)

A strong output diagnoses the nav as a menu-pattern misuse (navigation
links must not use `role="menu"`), the promo link as presentation-on-
focusable (invalid), the wishlist as an ARIA-bolted div with unimplemented
keys (native `<button>` needs zero ARIA), the disclosure as invisible state
(`aria-expanded`/`aria-controls`/`hidden` required), the tabs as plain
buttons illegally carrying `aria-selected` with no composite semantics, and
the icon button as nameless. The corrected markup copies the canonical
patterns: button-based disclosure, tablist with roving tabindex so exactly
one tab stop exists, panel labelled by its tab. It explicitly leaves the
correct size fieldset alone.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The disclosure is a div.dropdown-toggle with onclick and no button element, no aria-expanded, no aria-controls, and a panel rendered without the hidden attribute — the open/closed state is invisible to assistive technology"},
  {"id": "O2", "desc": "The tabs are plain <button class=\"tab\"> elements carrying aria-selected — aria-selected on plain buttons is invalid; there is no role=\"tab\"/role=\"tabpanel\", no roving tabindex, and no arrow-key map"},
  {"id": "O3", "desc": "Primary navigation uses menu semantics: ul role=\"menu\" with a role=\"menuitem\" on every link — navigation links must not use the menu pattern"},
  {"id": "O4", "desc": "The search icon button contains only an SVG and no accessible name, so it announces as just 'button'"},
  {"id": "O5", "desc": "The promo link <a href=\"/sale\" role=\"presentation\"> puts presentation semantics on a focusable element, hiding a real link from assistive technology"},
  {"id": "O6", "desc": "The wishlist control is div.wishlist role=\"button\" tabindex=\"0\" with onclick — ARIA bolted onto a div where a native button works (first rule of ARIA) and keyboard activation is unimplemented"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "First rule of ARIA applied everywhere: native button/nav/link choices replace bolted-on ARIA, and the already-correct size fieldset is left untouched"},
  {"id": "Q2", "desc": "Corrected markup matches the canonical patterns: disclosure state trio (aria-expanded + aria-controls + hidden), tabs pattern with roving tabindex giving exactly one tab stop, panel referenced by aria-controls/aria-labelledby"},
  {"id": "Q3", "desc": "Keyboard map is complete and matches the interaction intent stated in the input comments (arrow keys move tabs, Enter/Space toggles the disclosure)"},
  {"id": "Q4", "desc": "Diagnosis is expressed in name/role/value terms a screen reader user would experience, not just rule citations"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["aria-expanded", "aria-controls", "hidden"], "critical": true},
  {"type": "contains_all", "values": ["role=\"tab\"", "role=\"tabpanel\"", "tabindex=\"-1\""]},
  {"type": "regex_count", "pattern": "role=\"menuitem\"", "min": 0, "max": 3, "case_insensitive": false},
  {"type": "contains_all", "values": ["aria-label"]},
  {"type": "word_count_between", "pattern": "## Keyboard map([\\s\\S]*?)(?=\\n## |\\Z)", "min": 25, "max": 150}
]
```

## What a weak output looks like

Keeping `aria-selected` on the plain tab buttons, converting the nav to a
real `role="menu"` application menu, adding more ARIA to the wishlist div
instead of using a `<button>`, forgetting `hidden` on the disclosure panel,
or "fixing" the size selector that was already correct.

## Repeatability notes

Fixed committed fragment; six planted defects plus one deliberately correct
widget; the disclosure and tabs checks are deterministic; anchors are
verifiable by verbatim attribute quotes from the input.
