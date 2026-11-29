---
id: eval-ui-ux-responsive-design-001
domain: ui-ux
title: Responsive remediation of a pricing page failing the mobile failure-pattern sweep
version: "2.0"
skills-under-test:
  - ui-ux/responsive-design
input-files:
  - input/pricing-page.html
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

Audit the provided pricing page (`input/pricing-page.html`) with the
responsive-design skill's failure-pattern sweep and produce a remediation
plan a developer can implement without making further decisions. Do not
rewrite the page; prescribe changes. Every fix must name the selector and
concrete values.

## Real input

`input/pricing-page.html` — a complete pricing page (header nav, hero with
fixed-width screenshot, 3 plan cards, add-on chips, 6-column comparison
table, hover-only tooltip) whose CSS plants six responsive defects across
the failure-pattern checklist, including five hand-patched `@media` blocks
and a table with `min-width: 980px`.

## Required output

A Markdown document with exactly these sections:

1. `## Failure-pattern sweep` — a table with one row per failure pattern
   (horizontal scroll, cramped touch targets, hover-gated content,
   fixed-width media, squished tables, stacked buttons off-screen, text
   orphaning) and pass/fail at 320 / 375 / 768 / 1024 / 1440 px, judged
   against the actual code.
2. `## Findings` — numbered; each finding quotes the exact offending CSS,
   names the failure pattern, and gives the fix as selector + property +
   concrete value (e.g. an `overflow-x: auto` wrapper, one `clamp()` per
   type role, `44×44 px` targets with ≥8 px gaps).
3. `## Responsive contract` — labeled lines: `Min width supported:` (320 px),
   `Breakpoints:` (≤5, each with a content-derived reason, no device
   names), `Container-query candidates:` (which components), `Touch-target
   rule:` (state the 44×44 px minimum explicitly), `Hover/touch rule:`.

## Expected output (reference)

A strong output: finds all six seeded defects (980px table without a
scroll wrapper, hover-only tooltip, 3px/8px chips with 4px gaps, five
font-size-tweaking media queries, `repeat(3, 1fr)` grid that only
collapses at 480px, `width: 1180px` hero image), maps each to the correct
failure pattern, replaces per-breakpoint font-size overrides with one
clamp() per role, and records a contract with ≤5 reasoned breakpoints
plus container-query candidates for the cards/chips.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Horizontal scroll: .compare-table sets min-width: 980px with no overflow wrapper, so the page scrolls sideways at 320-980px widths"},
  {"id": "O2", "desc": "Hover-gated content: .help-trigger:hover .help-pop { display: block; } is the only way to open the VAT primer tooltip — no :focus-within pairing and no pointer:coarse tap-to-open, so touch users can never read it"},
  {"id": "O3", "desc": "Cramped touch targets: add-on chips use padding: 3px 8px and margin-right: 4px — roughly 27px tall with 4px gaps, far below the 44x44 px minimum with 8px separation"},
  {"id": "O4", "desc": "Per-breakpoint type overrides: five @media blocks (900/768/640/480/360) each hand-tune font-size (e.g. .hero h1 at 34/30/26/22/20px) instead of one clamp() per role, and no breakpoint has a recorded content-derived reason"},
  {"id": "O5", "desc": "Squished cards: .cards uses grid-template-columns: repeat(3, 1fr) and only collapses to 1fr at max-width: 480px, so between 480-768px three plan cards are squeezed side by side"},
  {"id": "O6", "desc": "Fixed-width media: .hero-img has width: 1180px with no max-width: 100%, overflowing every viewport narrower than ~1244px"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every fix names the selector and concrete values; no advice like 'make it responsive' without numbers"},
  {"id": "Q2", "desc": "Proposed breakpoint set is ≤5, each justified by a content break (not a device name), with fluid units/clamp doing the scaling work"},
  {"id": "Q3", "desc": "Sweep table covers all five widths 320/375/768/1024/1440 and each seeded defect is mapped to the correct failure pattern"},
  {"id": "Q4", "desc": "Scoped to the provided page: no invented defects, no gratuitous page rewrite"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Failure-pattern sweep", "## Findings", "## Responsive contract"], "critical": true},
  {"type": "contains_all", "values": ["320", "375", "768", "1024", "1440"]},
  {"type": "contains_any", "values": ["pointer: coarse", "pointer:coarse", "focus-within"]},
  {"type": "regex", "pattern": "44\\s*(?:px)?\\s*[x×]", "case_insensitive": false},
  {"type": "regex_count", "pattern": "clamp\\(", "min": 1, "max": 20, "case_insensitive": false}
]
```

## What a weak output looks like

Generic advice ("add media queries", "use a responsive framework") without
quoting the planted CSS; fixing the table but missing the hover-only
tooltip; keeping device-named breakpoints with no reasons; a sweep table
that marks rows pass/fail without reading the actual code.

## Repeatability notes

Input is committed and hashed. The six defects are fixed strings in the
CSS. Format checks are deterministic (section headers, five sweep widths,
touch-target notation, clamp usage).
