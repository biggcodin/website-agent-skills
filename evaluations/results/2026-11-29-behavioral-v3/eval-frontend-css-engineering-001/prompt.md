# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/css-engineering
```markdown
---
name: css-engineering
description: >-
  Manages CSS at scale: cascade layers, specificity budgets, design tokens via
  custom properties, modern layout with grid/subgrid/container queries, naming
  conventions, and style isolation. Use when writing stylesheets, taming
  specificity wars, setting up or auditing a design-token system, or choosing
  a CSS architecture.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: css, cascade, design-tokens, layout, specificity
  related: component-architecture, semantic-html, frontend-architecture
---

# CSS Engineering

## Purpose

Establish a CSS architecture that stays predictable as the codebase grows:
a cascade the team can reason about, a specificity budget that is enforced,
tokens as the single source of design values, and modern layout primitives
used where they beat hacks. Output is a stylesheet structure (or refactor)
plus enforceable lint rules.

## When to use

- Starting a new stylesheet architecture or migrating a legacy one.
- Specificity conflicts: `!important` arms races, "why is this style winning".
- Introducing or auditing design tokens.
- Choosing layout tools (flex/grid/subgrid/container queries) for a component.

## When not to use

- One-off visual tweaks in an app with a working architecture — follow it.
- Component API design (use `component-architecture`).
- Element semantics (use `semantic-html`).

## Prerequisites

- Browser support matrix agreed (determines container-query/subgrid usage).
- If a component framework (CSS Modules, Tailwind, vanilla-extract) is pinned,
  map its concepts onto the layer model in
  `references/css-architecture-deep-dive.md` rather than inventing new ones.

## Procedure

1. **Define the cascade layer order once** and write it at the top of the
   entry stylesheet. Every later rule must land in one of these layers:

```css
@layer reset, tokens, base, layout, components, utilities;
/* Precedence: later layers win. Unlayered styles beat all layers —
   treat unlayered CSS as "last-resort override" and count its lines. */
```

   Third-party/vendor CSS included: it never lands unlayered in the global
   stylesheet — wrap it in its own layer (e.g. `@layer vendor`), scope it
   to its widget root, and treat the vendor file as immutable (override
   via layers, not edits).

2. **Set the specificity budget**: max `0-2-0` inside `components`
   (single class + one pseudo-class), max `0-1-0` in `base`. Zero
   `!important` except inside `utilities` to win over layered styles.
   Enforce with stylelint rules (`max-specificity`, `declaration-no-important`).
3. **Extract design tokens** as custom properties on `:root` in the `tokens`
   layer. Name by role, not by value: `--color-text-primary`, not
   `--color-gray-800` (values change; roles persist). Every component
   declaration consumes tokens; raw hex/px literals are lint errors.
4. **Pick layout per problem**: flex for one-dimensional content flow, grid
   for two-dimensional alignment, `subgrid` when nested items must align to
   the parent's tracks, container queries when a component must respond to
   its container rather than the viewport.
5. **Convert viewport breakpoints to container queries** for reusable
   components (cards, sidebars, widgets). Keep viewport media queries only
   for page-level chrome (navigation collapse, page margins).
6. **Choose a naming scheme** and apply it consistently: BEM
   (`block__element--modifier`) for plain CSS; scoped/CSS-Modules class names
   for framework styles. One scheme per codebase; document exceptions.
7. **Extract critical CSS**: inline the above-the-fold styles (< 14 KB
   compressed) in the HTML head, defer the rest with `rel="preload"` +
   async pattern. Verify with the performance panel that no render-blocking
   stylesheet remains (see `../../../references/core-web-vitals-thresholds.md`).
8. **Isolate third-party or embedded styles**: scope embeds with `all:
   revert` + shadow DOM or an `@scope` block; never inject a widget's CSS into
   the global `base` layer.

Token pattern (Step 3):

```css
@layer tokens {
  :root {
    --color-text-primary: oklch(0.2 0.02 260);
    --space-md: 1rem;
    --radius-card: 12px;
  }
  @media (prefers-color-scheme: dark) {
    :root { --color-text-primary: oklch(0.93 0.01 260); }
  }
}
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| Style must override everything, once | Utility layer class (`!important` allowed there only) |
| Reusable card must adapt to sidebar vs main width | Container query on the card |
| Nested list must align with parent grid gutters | `subgrid` on the nested grid |
| Two rules conflict at equal specificity | Move the intended winner to a later layer — do not add specificity |
| New design value needed | Add a token first; reference it; never inline the literal |
| Media query duplicating a container query result | Delete the media query for component-internal behavior |
| Third-party widget styles leaking | Shadow DOM or `@scope` boundary |

## Verification

- stylelint passes: specificity budget respected, no `!important` outside
  utilities, no raw color/length literals in components.
- `@layer` declaration exists exactly once; grep confirms no unlayered rules
  outside a documented override file.
- Dark mode: toggling `prefers-color-scheme` changes only token values —
  visual snapshot diff shows no layout breakage.
- Container query components render correctly at 3 container widths (narrow,
  medium, full) in a test page, independent of viewport.
- Lighthouse: no render-blocking CSS on the tested route; inline critical CSS
  ≤ 14 KB.
- Cascade check: DevTools "Styles" panel shows the winning rule from the
  expected layer for each spot-checked element.

## Failure handling

- Existing CSS is unlayered and unmanageable: wrap existing files into layers
  by role (reset/base/components) without rewriting rules — layering alone
  normalizes precedence; refactor selectors incrementally after.
- `!important` found in components: identify the competing rule, move the
  winner to a later layer or utility, remove the flag; do not stack more.
- Container queries unsupported in target browsers: fall back to a viewport
  media query at the coarsest equivalent width and log a upgrade task.
- Token proliferation (> ~200 tokens): audit for near-duplicates, merge to
  scales (spacing, radius) before adding new ones.

## Limitations

- Does not pick between Tailwind/CSS Modules/CSS-in-JS wholesale — it defines
  the layer/token model any of them must respect.
- `@scope` and `subgrid` support varies; verify against the support matrix.
- Print styles and email HTML are out of scope.

## Completion criteria

- Layer order declared, specificity budget linted, zero stray `!important`.
- Token layer exists; components consume tokens only.
- Layout choices documented per component (flex/grid/subgrid/container).
- Critical CSS inlined and verified non-blocking on a top-traffic route.

```

## Task
Refactor `input/main.css`, the unlayered storefront entry stylesheet. Applying the css-engineering skill, audit it against the cascade-layer model, the specificity budget, and the token rules, then produce the refactored stylesheet: layer order declared once at the top, tokens named by role and consumed everywhere, the product-card rules rewritten within budget, the card's responsive behavior moved to the correct layout primitive, and the vendor CSS isolated — plus the stylelint rules that keep it that way.

## Input

### File: input/main.css
```
/* main.css — storefront entry stylesheet.
   Imported once in main.tsx. No cascade layers are declared; new rules are
   appended at the bottom so "later = wins" is the only ordering rule. */

:root {
  --color-gray-800: #111827;
  --color-gray-100: #f3f4f6;
  --color-blue-500: #3b82f6;
  --color-sale: #b12704;
  --size-14: 14px;
  --size-16: 16px;
  --size-24: 24px;
}

body {
  margin: 0;
  font-family: Inter, system-ui, sans-serif;
  color: #111827;
  background: #ffffff;
}

a { color: #3b82f6; }

/* ---------- product cards: rendered in BOTH the 280px sidebar and the
   960px main column; same component, two container widths ---------- */

.product-card {
  display: grid;
  grid-template-columns: 96px 1fr;
  gap: 16px;
  padding: 16px;
  border: 1px solid #e5e7eb;
}

.product-card__thumb { width: 96px; height: 96px; object-fit: cover; }
.product-card__title { font-size: 16px; font-weight: 600; }

@media (max-width: 768px) {
  .product-card { grid-template-columns: 1fr; }
  .product-card__thumb { width: 100%; height: 180px; }
}
/* NOTE: the media query above was tuned for the main column, but it also
   collapses the card layout inside the wide sidebar on small phones —
   the card should react to its container, not the viewport. */

/* legacy retail theme fights the new theme over the price color */
.theme-dark .price { color: #d7c6a8; }
.product-card .price { color: #b12704 !important; } /* keep — dark theme keeps winning otherwise */

#shop .product-list .product-card .card-body a.product-link span.price {
  font-size: 14px;
  font-weight: 700;
  color: #b12704;
}

/* ---------- comparison table ---------- */
.compare-table td.promo { color: #b12704; font-size: 14px; }
.compare-table .best-plan td { background: #f3f4f6; }
.compare-table td { padding: 12px; border-bottom: 1px solid #e5e7eb; }

/* ---------- mixed naming from the 2023 migration ---------- */
.cardTitle { letter-spacing: 0.02em; }      /* old camelCase, still used */
.product-card__title { margin: 0 0 4px; }   /* BEM, added later */

/* ---------- vendor paste ---------- */
/* The chat vendor told us to "just include this in the global stylesheet". */
.chat-widget {
  position: fixed;
  bottom: 0;
  right: 0;
  width: 320px;
  z-index: 9999;
  font-family: Arial, sans-serif;
}
.chat-widget button { background: #111827; color: #ffffff; padding: 8px 16px; }

/* ---------- form row ---------- */
.field-label { font-size: 14px; color: #111827; }
.field-input {
  padding: 8px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
}

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Layer audit` — each violation with the quoted construct and the rule it breaks (unlayered rules, `!important` outside utilities, specificity budget, raw literals, global vendor CSS, naming inconsistency).
- `## Refactored stylesheet` — one fenced ```css block: the `@layer reset, tokens, base, layout, components, utilities;` declaration first; a `tokens` layer with role-named custom properties on `:root`; the product-card and price rules rewritten inside the `components` layer within the 0-2-0 budget (no `!important` — the dark-theme/price conflict resolved by layer order); a container query for the card; vendor styles excluded or wrapped in an isolation boundary.
- `## Token table` — every value-named token and raw literal mapped to its role-named replacement (`--color-gray-800` → role name, etc.).
- `## Lint rules` — the stylelint rules that enforce the budget (name the specific rules, e.g. `max-specificity`, `declaration-no-important`) and what each prevents.

