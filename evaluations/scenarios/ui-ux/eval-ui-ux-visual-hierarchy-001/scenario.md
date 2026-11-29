---
id: eval-ui-ux-visual-hierarchy-001
domain: ui-ux
title: Hierarchy repair of a workspace home with two competing focal points and off-scale spacing
version: "2.0"
skills-under-test:
  - ui-ux/visual-hierarchy
input-files:
  - input/workspace-home.html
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

The Draftline workspace home (`input/workspace-home.html`) has no clear
primary action — users "click around and leave". Using the
visual-hierarchy skill's six-step analysis and lever system, diagnose the
layout and prescribe a hierarchy repair: one focal point, four-lever
assignments with numbers, spacing snapped to the 4/8 scale, progressive
disclosure to ≤7 primary items, and a priority list of at most 3 changes
first.

## Real input

`input/workspace-home.html` — a complete workspace home (top bar with a
loud Upgrade banner, hero with a washed-out "New project" CTA, 5 filter
chips, 12 project cards in a 3-column grid) whose CSS plants six defects:
two max-weight competing elements, CTA contrast ≈2.6:1, off-scale gaps
(6/18/30 px), a flat 15/16/17px type ladder, 17 primary items with no
disclosure, and focal whitespace of 4px/8px around the CTA.

## Required output

A Markdown document with exactly these sections:

1. `## Focal point` — the single element that gets max visual weight
   after the fix (named by selector), the scan-pattern call (Z or F) for
   this viewport, and what survives the squint test.
2. `## Lever assignment` — a table: Element | Size (px and the ≥1.2×
   ratio to the adjacent level) | Contrast (ratio and colors, focal ≥4.5:1)
   | Position | Whitespace (padding values from the 4/8 scale).
3. `## Spacing and disclosure fixes` — each off-scale value in the page
   (with its selector) snapped to the nearest 4/8-scale step; the plan
   for getting primary items ≤7 (what moves behind "More"/a second step)
   while keeping disclosed items reachable.
4. `## Priority fixes` — at most 3 changes first, ordered by lever
   strength (size → contrast → whitespace → position), each naming the
   selector and the concrete value; deferred fixes listed separately;
   one line on the 375 px re-check.

## Expected output (reference)

A strong output: names the New project CTA as the single focal point
(demoting the Upgrade banner to a border-only/text treatment), fixes the
CTA fill to a ≥4.5:1 pair, creates a ≥1.2× type step ladder, snaps
18px→16px (or 24px), 30px→32px, 6px→8px, collapses the 12 cards + 5
chips to ≤7 primary items with the rest behind disclosure that stays
reachable, gives the focal point 1.5–2× surrounding padding, and orders
the first three changes by lever strength with a 375 px re-check.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Two max-weight elements compete for focus: the filled #0f62fe banner 'Upgrade to Pro — 30% off' (20px bold, top bar) and the 'New project' CTA — the page has no single focal point"},
  {"id": "O2", "desc": "Primary CTA contrast: white text on #7fa6c9 is roughly 2.6:1, below the 4.5:1 minimum, while the promo banner (~5:1) is the highest-contrast actionable element on the page"},
  {"id": "O3", "desc": "Off-scale spacing: .card-grid gap 18px, .panel padding 30px, .meta-row margin-top 6px — none are steps on the 4/8 scale (4/8/12/16/24/32/48/64/96)"},
  {"id": "O4", "desc": "Flat type ladder: .summary 15px, .card-title 16px, .section-heading 17px — adjacent ratios of about 1.06-1.07x, far below the >=1.2x rule"},
  {"id": "O5", "desc": "17 primary items on one viewport: 12 project cards plus 5 filter chips — over the <=7 rule with no progressive disclosure (80% of sessions need <=3 primary choices)"},
  {"id": "O6", "desc": "Focal whitespace inverted: .cta-row has margin-top: 4px under the heading and .hero padding is 8px — the focal point needs 1.5-2x the surrounding padding"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Exactly one focal point is chosen and defended; the scan pattern (Z or F) is named and applied consistently"},
  {"id": "Q2", "desc": "All post-fix values are internally consistent and on-scale: spacing snaps to 4/8 steps, adjacent type levels differ >=1.2x, focal contrast >=4.5:1"},
  {"id": "Q3", "desc": "The first pass changes at most 3 things ordered by lever strength; the rest is deferred explicitly, not scattered across ten tweaks"},
  {"id": "Q4", "desc": "Scoped to the provided page: no invented elements, and the Upgrade banner is de-emphasized, not deleted (the business goal survives)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Focal point", "## Lever assignment", "## Priority fixes"], "critical": true},
  {"type": "regex", "pattern": "4\\.5\\s*:\\s*1", "case_insensitive": false},
  {"type": "regex_count", "pattern": "\\b(?:6|18|30)\\s*px\\b", "min": 2, "max": 12, "case_insensitive": false},
  {"type": "regex", "pattern": "1\\.2[0-9]?\\s*(?:×|x)", "case_insensitive": false},
  {"type": "regex_count", "pattern": "^##\\s", "min": 3, "max": 12, "case_insensitive": false}
]
```

## What a weak output looks like

Declaring both the banner and the CTA "co-focal" or "balanced"; raising
the CTA contrast without demoting the banner; generic spacing advice
("add more whitespace") without snapping 6/18/30 to scale steps; hiding
the filter chips or cards without saying how disclosed items stay
reachable; a fix list of 8+ simultaneous changes with no lever ordering.

## Repeatability notes

Input is committed and hashed; the competing pair, the contrast pair,
off-scale values, and the item count are fixed strings. Format checks
(sections, contrast target, off-scale citations, ratio notation) are
deterministic.
