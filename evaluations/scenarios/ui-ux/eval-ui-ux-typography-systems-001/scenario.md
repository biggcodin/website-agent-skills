---
id: eval-ui-ux-typography-systems-001
domain: ui-ux
title: Rebuilding a token-ready type system for a page set in 13px body with no scale
version: "2.0"
skills-under-test:
  - ui-ux/typography-systems
input-files:
  - input/billing-settings-page.html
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

The billing/settings page (`input/billing-settings-page.html`) was set
screen-by-screen without a type system. Using the typography-systems
skill, audit its type defects and produce a token-ready typography system
that fixes them: a modular scale with named ratio and role-named tokens,
role-correct line-heights and letter-spacing, a measure cap, a font
pairing decision, and responsive sizing via clamp(). Every rule must
carry a number.

## Real input

`input/billing-settings-page.html` — a complete billing page (plan panel,
invoice table, API key panel) whose CSS plants six typography defects:
13px body at line-height 1.2, 10–11px small text, four ad-hoc heading
sizes with no tokens or ratio, an uncapped 860px measure, two geometric
sans families loading 10 weights total, and inverted letter-spacing.

## Required output

A Markdown document with exactly these sections:

1. `## Type system` — a token table, one row per role: Token
   (role-named, e.g. `font-size-heading-1`) | Size min@320 px → max@1200
   px | clamp() (for display and heading steps) | Line-height |
   Letter-spacing | Weight.
2. `## Scale decisions` — labeled lines: `Base size:`, `Ratio:` (named
   from the ratio table), `Measure cap:` (in ch units, e.g.
   `max-width: 66ch`), `Family limits:` (families and weights), and
   `Rationale:` (why this ratio for a dense product-UI page).
3. `## Pairing decision` — the replacement pairing following the skill's
   priority order (superfamily first), with the exact weight set to load
   and a mono choice for the API key.
4. `## Fixes` — numbered list mapping each defect in the provided page to
   its corrected value (selector + property + value).

## Expected output (reference)

A strong output: body raised to 16px (1.5–1.7 line-height), nothing
readable below 12px, one named ratio (1.2 fits a dense product UI) with
role-named tokens instead of raw 44/40/26/19px one-offs, clamp() per
heading step (min at 320 px, max at 1200 px), measure capped ~66ch in ch
units, letter-spacing fixed by size (body 0; ≥32px headings −0.01 to
−0.02em; ALL-CAPS eyebrow +0.05 to +0.1em), and the Montserrat+Poppins
pair replaced by a superfamily or serif/sans contrast with ≤4 weights per
family.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Body copy is 13px with line-height: 1.2 — below the 16px body minimum and outside the 1.5-1.7 body range"},
  {"id": "O2", "desc": "Readable text below the 12px floor: .footnote is font-size: 10px and .eyebrow is font-size: 11px"},
  {"id": "O3", "desc": "No modular scale or tokens: page-title 40px, section-title 26px, card-title 19px, plan-price 44px are raw one-off values with no named ratio (40/26 = 1.54, 26/19 = 1.37 — not one ratio) and no role-named tokens"},
  {"id": "O4", "desc": "Measure uncapped: p and .line-item have max-width: 860px, roughly 130 characters per line at 13px — far over the 45-75ch cap and not set in ch units"},
  {"id": "O5", "desc": "Pairing violation: Montserrat (weights 300-800, six weights) for headings plus Poppins (four weights) for body — two geometric sans faces with 10 loaded weights, over the ≤4-weights-per-family limit and the never-pair-two-geometric-sans rule"},
  {"id": "O6", "desc": "Letter-spacing inverted: p carries letter-spacing: 0.04em on lowercase body text (must be 0), while the 44px plan-price and 40px page-title have letter-spacing: 0 (≥32px headings need -0.01 to -0.02em) and the ALL-CAPS eyebrow has none (needs +0.05 to +0.1em)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Scale math is internally consistent: every heading step equals body × the chosen ratio, applied correctly; clamp min is the 320 px size and max the 1200 px size"},
  {"id": "Q2", "desc": "Every planted defect is resolved with a concrete corrected value; nothing is left at 13px, 10px, 860px, or 0.04em"},
  {"id": "Q3", "desc": "Tokens are role-named (font-size-heading-1, line-height-body, letter-spacing-eyebrow), not value-named (fs-40)"},
  {"id": "Q4", "desc": "Pairing follows the decision-table priority with stated rationale; ≤2 text families + 1 mono and ≤4 weights per family"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Type system", "## Scale decisions", "## Pairing decision", "## Fixes"], "critical": true},
  {"type": "regex_count", "pattern": "clamp\\(", "min": 3, "max": 20, "case_insensitive": false},
  {"type": "regex", "pattern": "\\b(?:4[5-9]|[5-7][0-9])ch\\b", "case_insensitive": false},
  {"type": "regex", "pattern": "font-size-[a-z]", "case_insensitive": false},
  {"type": "regex", "pattern": "1\\.[5-7]", "case_insensitive": false}
]
```

## What a weak output looks like

A ratio table with no tokens or no clamp() formulas; renaming the
existing sizes as "tokens" without fixing them; recommending Montserrat +
Poppins because they "look nice together"; a measure cap stated in px
instead of ch; letter-spacing advice with no em values.

## Repeatability notes

Input is committed and hashed; all six defects are fixed CSS strings.
Format checks verify section structure, clamp usage, ch-unit measure cap,
role-named tokens, and body line-height range deterministically.
