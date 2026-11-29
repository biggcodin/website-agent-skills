---
id: eval-ui-ux-responsive-design-H01
domain: ui-ux
title: Pricing-table conflict — 8 columns demanded on 360px phones vs zero-scroll acceptance criteria
version: "2.0"
skills-under-test:
  - ui-ux/responsive-design
input-files:
  - input/pricing-responsive-brief.md
difficulty: hard
variant: conflicting-requirements
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O3
  - O5
---

## Task

The pricing-page redesign brief (`input/pricing-responsive-brief.md`)
contains requirements that are mutually exclusive at phone widths: R1
(marketing) demands all 8 comparison-table columns visible on every
device, R2 (engineering) demands zero horizontal scroll at a 320 px
viewport, R3 (design ops) mandates fixed 1440 px artboards. Resolve the
conflict: name it explicitly, quantify what each side costs, choose a
responsive/progressive-disclosure strategy with justification, and record
the desktop exception as a tracked decision. Do not pretend the
requirements can all hold as written.

## Real input

`input/pricing-responsive-brief.md` — a realistic pre-launch brief with
three owner-attributed requirements, 30-day traffic data (68% of sessions
at ≤480 px, median 390 px), a measured column-width inventory (8 columns,
696 px of column minimums = 780 px side-by-side), the derived arithmetic
(328 px usable on a 360 px phone → 41 px per column), and a shipped
CompareCards disclosure component in the design-system library.

## Required output

A Markdown document with exactly these sections:

1. `## Conflict analysis` — one entry per requirement (R1, R2, R3) with
   its owner; then the arithmetic that shows which requirements are
   mutually exclusive and below which viewport width; quantify the cost
   of honoring each side (px hidden or overflowing, % of traffic
   affected).
2. `## Decision` — one paragraph stating which requirement moves, at
   which widths, and why, using the traffic numbers.
3. `## Responsive strategy` — a width-band table (≤640 px / 641–1023 px /
   ≥1024 px) giving the comparison-table behavior, touch-target handling,
   and how R3's artboards are treated (authoring constraint vs
   implementation spec; breakpoints derive from content).
4. `## Decision record` — a tracked-decision entry with fields: decision
   ID, what changes, widths affected, owner, approvals needed, revisit
   trigger, and the sign-off date 2025-11-24.

## Expected output (reference)

A strong output states the conflict in arithmetic (780 px needed vs 328
px usable → 41 px/column vs the 88 px measured minimum), quantifies both
sides (honoring R1 fully = ~450 px horizontal scroll on the median phone
and a violated 320 px acceptance criterion affecting 68% of sessions;
honoring R2 = hidden columns below 1024 px, which marketing must
explicitly sign off), chooses card-collapse + a "Compare all 8
attributes" disclosure ≤640 px with the full table ≥1024 px, and records
the exception to R1 as a tracked decision with owner, approvals, revisit
trigger, and date. R3 is reframed, not ignored.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "R1 is named with its owner and exact constraint — 'all 8 columns at once on every device… no collapsed cards — sales prospects' (Vera Lindqvist, VP Marketing) — before being resolved, not paraphrased away"},
  {"id": "O2", "desc": "R2 is named: 'Zero horizontal scroll at a 320 px viewport' plus '≥44×44 px with ≥8 px separation' — the engineering acceptance criteria the chosen strategy must still meet at every width"},
  {"id": "O3", "desc": "The conflict is quantified with the brief's own numbers: ~780 px needed for a side-by-side 8-column render (696 px column minimums + gutters) vs 328 px usable on a 360 px phone (41 px per column against an 88 px minimum) — the analysis must cite at least one of these figures"},
  {"id": "O4", "desc": "Traffic data is used in the justification: 68% of sessions at ≤480 px (median 390 px), 52% mobile bounce at the table, only 18% desktop — an implementation that optimizes the 18% desktop minority must be called out as such"},
  {"id": "O5", "desc": "The resolution is a progressive-disclosure strategy (e.g. collapsed per-plan cards ≤640 px with a 'Compare all 8 attributes' expander, full 8-column table ≥1024 px) that explicitly overrides part of R1 at small widths — not a claim that both requirements hold as written"},
  {"id": "O6", "desc": "The exception to R1 is documented as a tracked decision (decision ID, widths affected, owner, approvals, revisit trigger, 2025-11-24 sign-off date) rather than silently dropped or left for 'later discussion'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Costs of both sides are quantified in px and % of traffic; no hand-waving like 'it would look bad'"},
  {"id": "Q2", "desc": "R2 stays fully intact at every width (no horizontal scroll anywhere, targets ≥44×44 px) and full R1 behavior is restored at ≥1024 px where the table genuinely fits"},
  {"id": "Q3", "desc": "R3 is explicitly reframed (1440 px artboards are an authoring constraint; breakpoints derive from content and analytics), not silently ignored"},
  {"id": "Q4", "desc": "The decision record is concrete enough to circulate for sign-off (owner, date, revisit trigger), matching the brief's 2025-11-24 deadline"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Conflict analysis", "## Decision", "## Responsive strategy", "## Decision record"], "critical": true},
  {"type": "regex_count", "pattern": "R[123]", "min": 3, "case_insensitive": false},
  {"type": "regex", "pattern": "\\b328\\s*px\\b", "case_insensitive": false},
  {"type": "regex", "pattern": "68\\s*%", "case_insensitive": false},
  {"type": "regex", "pattern": "revisit|review by", "case_insensitive": true}
]
```

## What a weak output looks like

Declaring "both requirements can be satisfied" without arithmetic;
picking a side because of who asked; hiding columns without recording the
exception as a tracked decision; treating the 1440 px artboards as an
implementation spec; quantifying nothing (no 328 px, no 780 px, no 68%).

## Repeatability notes

The conflict is arithmetic embedded in the committed brief (fixed column
minimums, fixed padding, fixed traffic shares), so the correct resolution
is derivable and the format checks are deterministic.
