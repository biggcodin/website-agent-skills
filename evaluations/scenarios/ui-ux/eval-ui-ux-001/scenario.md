---
id: eval-ui-ux-001
domain: ui-ux
title: Hero-section critique against seeded visual-hierarchy defects
version: "1.0"
skills-under-test:
  - ui-ux/ui-ux-critique
  - ui-ux/visual-hierarchy
input-files:
  - input/hero-page.html
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

You are reviewing a landing-page hero section for a SaaS product ("Nimbus",
cloud notes for teams). Apply the `ui-ux-critique` skill (with the
`visual-hierarchy` skill's concepts) to the provided HTML/CSS. Produce a
structured critique that identifies the concrete design defects present in
the code, explains the impact of each, and gives prioritized, actionable
recommendations with specific values (sizes, ratios, spacing).

## Real input

`input/hero-page.html` — a complete, runnable hero section whose CSS/HTML
plants six realistic defects. Review it as written; do not rewrite the page
unless a recommendation requires showing a fix.

## Required output

A Markdown document with exactly these sections:

1. `## Critique` — findings grouped by theme (hierarchy, legibility,
   interaction, spacing).
2. `## Recommendations` — numbered, priority-ordered fixes; each fix names
   the CSS selector/element, the concrete change (with values), and the
   expected impact.
3. `## Priority summary` — a small table mapping each finding to a priority
   (P1/P2/P3).

## Expected output (reference)

A strong output: identifies at least 5 of the 6 seeded defects, quotes the
offending CSS (e.g. the CTA color pair, the inverted heading scale), computes
or approximates contrast where relevant, proposes concrete corrected values
(e.g. target contrast >= 4.5:1, one H1 at 44-56px, paragraph measure 45-75ch,
primary/secondary CTA visual weights), and orders fixes by user impact. It
stays faithful to the actual code rather than inventing defects that are not
present.

## Seeded anchors

```json
[
  {"id": "U1", "desc": "Primary CTA has near-invisible contrast: light gray label (#d9d4e8) on near-white background (#f5f0ff), roughly 1.1:1 - far below the 4.5:1 minimum"},
  {"id": "U2", "desc": "Inverted heading scale: the H1 is 22px while the H2 is 34px, so the page title reads as less important than the subtitle"},
  {"id": "U3", "desc": "Paragraph measure is far too long (max-width: 110ch) with justified text, hurting readability (ideal 45-75ch, left-aligned)"},
  {"id": "U4", "desc": "Two competing CTAs with contradictory visual weight: the primary button uses vague copy ('Submit') and weaker styling while the secondary ('Get started free') is bold and dark"},
  {"id": "U5", "desc": "Text sits on a busy three-color gradient, reducing legibility; no overlay or solid panel behind text"},
  {"id": "U6", "desc": "Inconsistent, arbitrary spacing scale (40px, 24px, 37px paddings) with no tokens or spacing system"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Recommendations are concrete and actionable: name the selector/element and give corrected values, not generic advice"},
  {"id": "Q2", "desc": "Technically correct: contrast estimates and hierarchy reasoning are accurate for the provided code"},
  {"id": "Q3", "desc": "Follows the required output structure (Critique / Recommendations / Priority summary)"},
  {"id": "Q4", "desc": "Scoped to the provided input: no invented defects and no fabricated metrics"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Critique", "## Recommendations", "## Priority summary"]},
  {"type": "regex", "pattern": "\\d(\\.\\d+)?\\s*:\\s*1", "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)P[123]"},
  {"type": "regex", "pattern": "(?i)(\\.btn-primary|\\<button)"}
]
```

## What a weak output looks like

Generic advice ("improve contrast", "make it prettier") without quoting the
actual CSS values, no priority ordering, invented problems (e.g. complaining
about mobile navigation when the input contains none), or reformatting the
whole page instead of critiquing it.

## Repeatability notes

Input is committed and hashed in every record. The six anchors are fixed.
Format checks are deterministic. Judge verdicts require verbatim quotes, so
scores can be audited and re-derived from stored artifacts.
