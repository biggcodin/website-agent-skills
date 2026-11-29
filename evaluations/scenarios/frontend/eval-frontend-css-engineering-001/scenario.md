---
id: eval-frontend-css-engineering-001
domain: frontend
title: Auditing an unlayered stylesheet with an !important price fight, value-named tokens, and viewport-queried cards
version: "2.0"
skills-under-test:
  - frontend/css-engineering
input-files:
  - input/main.css
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O4
---

## Task

Refactor `input/main.css`, the unlayered storefront entry stylesheet. Applying the css-engineering skill, audit it against the cascade-layer model, the specificity budget, and the token rules, then produce the refactored stylesheet: layer order declared once at the top, tokens named by role and consumed everywhere, the product-card rules rewritten within budget, the card's responsive behavior moved to the correct layout primitive, and the vendor CSS isolated — plus the stylelint rules that keep it that way.

## Real input

`input/main.css` — a ~85-line entry stylesheet with no `@layer` statement ("later = wins is the only ordering rule" per the header comment); a price-color arms race (`.theme-dark .price` loses to `.product-card .price { color: #b12704 !important; }` with a "keep — dark theme keeps winning otherwise" comment); a 0-7-1 specificity monster (`#shop .product-list .product-card .card-body a.product-link span.price`); value-named tokens (`--color-gray-800: #111827`, `--color-blue-500`) while component rules hardcode raw literals (`color: #111827`, `border: 1px solid #e5e7eb`, `border-radius: 12px`); a reusable `.product-card` that renders in both the 280px sidebar and the 960px main column but is responsive only via `@media (max-width: 768px)` ("the card should react to its container, not the viewport"); mixed naming (`.cardTitle` vs `.product-card__title`); and vendor chat-widget CSS pasted globally with `z-index: 9999`.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Layer audit` — each violation with the quoted construct and the rule it breaks (unlayered rules, `!important` outside utilities, specificity budget, raw literals, global vendor CSS, naming inconsistency).
- `## Refactored stylesheet` — one fenced ```css block: the `@layer reset, tokens, base, layout, components, utilities;` declaration first; a `tokens` layer with role-named custom properties on `:root`; the product-card and price rules rewritten inside the `components` layer within the 0-2-0 budget (no `!important` — the dark-theme/price conflict resolved by layer order); a container query for the card; vendor styles excluded or wrapped in an isolation boundary.
- `## Token table` — every value-named token and raw literal mapped to its role-named replacement (`--color-gray-800` → role name, etc.).
- `## Lint rules` — the stylelint rules that enforce the budget (name the specific rules, e.g. `max-specificity`, `declaration-no-important`) and what each prevents.

## Expected output (reference)

A strong output declares `@layer reset, tokens, base, layout, components, utilities;` exactly once and places every rewritten rule in a layer; resolves the price fight by moving the intended winner to a later layer (or into a utility) instead of stacking `!important`; rewrites the 0-7-1 selector to a single class within budget; introduces role-named tokens (`--color-text-primary`, `--color-surface`, `--radius-field`) and replaces raw hex/px in component rules; converts the card's `@media (max-width: 768px)` into a container query so the card adapts to sidebar vs main independent of viewport; isolates `.chat-widget` with `@scope` or shadow DOM rather than leaving it in the global sheet; and sets stylelint `max-specificity`, `declaration-no-important`, and a raw-literal ban as the enforcement.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "No @layer statement exists — the header comment admits 'new rules are appended at the bottom so \"later = wins\" is the only ordering rule', meaning every rule is unlayered and beats all layers; output must declare the layer order once and place each rule in a layer"},
  {"id": "O2", "desc": "'.product-card .price { color: #b12704 !important; }' beats '.theme-dark .price' only via the flag, commented 'keep — dark theme keeps winning otherwise' — output must resolve the arms race by layer order (move the intended winner to a later layer/utility), not by stacking more !important"},
  {"id": "O3", "desc": "'#shop .product-list .product-card .card-body a.product-link span.price' is ~0-7-1 specificity, far above the 0-2-0 components budget — output must rewrite it down to a budgeted selector"},
  {"id": "O4", "desc": "Tokens are named by value ('--color-gray-800: #111827', '--color-blue-500: #3b82f6') while component rules hardcode raw literals ('color: #111827', 'border: 1px solid #e5e7eb', 'border-radius: 12px') — output must introduce role-named tokens and consume them everywhere"},
  {"id": "O5", "desc": "'.product-card' renders in both the 280px sidebar and the 960px main column but is responsive only via '@media (max-width: 768px)' (the comment admits it 'collapses the card layout inside the wide sidebar on small phones'); output must convert this component-internal behavior to a container query"},
  {"id": "O6", "desc": "'.chat-widget' vendor CSS was pasted into the global stylesheet ('The chat vendor told us to \"just include this in the global stylesheet\".') with z-index: 9999 — output must isolate it via shadow DOM or an @scope boundary, never the global sheet"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Dark mode / theme behavior is token-driven: after the refactor, the price conflict is resolved structurally, and toggling the theme changes only token values"},
  {"id": "Q2", "desc": "The refactored stylesheet is complete enough to drop in: layer order, tokens, card rules, price rules, and isolation all present in one coherent block"},
  {"id": "Q3", "desc": "Layout choices are documented per component (grid/flex/container query) with the reasoning the skill requires"},
  {"id": "Q4", "desc": "Lint rules map one-to-one to the violations found, so the budget is enforced rather than aspirational"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Layer audit", "## Refactored stylesheet", "## Token table", "## Lint rules"], "critical": true},
  {"type": "regex", "pattern": "@layer\\s+reset,\\s*tokens,\\s*base,\\s*layout,\\s*components,\\s*utilities", "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "@container", "case_insensitive": false},
  {"type": "regex_count", "pattern": "--[a-z]+-[a-z-]+\\s*:", "min": 3, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 300, "max": 1400}
]
```

## What a weak output looks like

Raises the specificity of the dark-theme rule to out-shout the `!important`; adds a second `!important`; renames `--color-gray-800` to `--color-gray` (still value-named); swaps the media query for another media query with different breakpoints; moves `.chat-widget` into `base` "to keep it together with globals"; produces an audit with no stylesheet.

## Repeatability notes

Fixed committed stylesheet; anchors quote literal selectors and comments from it; format checks are deterministic (section presence, exact layer-order declaration, `@container` presence, token-definition count, word count).
