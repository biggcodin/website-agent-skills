---
name: visual-hierarchy
description: >-
  Establishes visual hierarchy using focal points, size, contrast, position,
  and whitespace levers, 12-column layout grids, 4/8px spacing scales, Z and F
  scan patterns, and progressive disclosure, including a fast visual analysis
  procedure for screenshots or code. Use when a layout needs a clear primary
  action, feels cluttered or flat, needs spacing or grid decisions, or when
  reviewing whether users will see the most important element first.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: visual-hierarchy, layout-grid, spacing, focal-point, scan-patterns, progressive-disclosure
  related: typography-systems, color-systems, landing-page-design
---

# Visual Hierarchy

This skill makes hierarchy a mechanical decision instead of taste: pick one focal point per viewport, then rank every remaining element with four levers (size, contrast, position, whitespace), place elements on a 12-column grid with a 4/8-based spacing scale, and hide depth behind progressive disclosure. It includes a six-step visual analysis procedure for screenshots or code, so an agent can diagnose "flat" or "cluttered" layouts and prescribe specific fixes. Type sizes are specified in typography-systems; color values in color-systems.

## When to use

- A page or screen feels visually flat, noisy, or has no clear entry point.
- Users miss the primary action or key content (found via 5-second tests or drop-off data).
- Building a new layout: grid, gutters, and spacing scale must be fixed first.
- Deciding what to show now versus behind a click — progressive disclosure.
- Trigger keywords: hierarchy, focal point, squint test, grid, gutter, whitespace, scan pattern, Z-pattern, F-pattern, progressive disclosure, visual weight.

## When not to use

- Choosing what a control does when pressed — interaction-design.
- Reading behavior over a multi-step flow — user-journey-mapping.
- Type scale ratios and font stacks — typography-systems (this skill consumes its outputs).
- Quantitative layout experiments — conversion-design (A/B the result instead).

## Prerequisites

- One viewport to design (or a screenshot/code of it) and one defined primary goal for it.
- The ranked list of content elements: which is #1, #2, #3 in importance. If unknown, get it from the product owner or journey map before touching layout.
- A spacing scale and grid defined in code or tokens (see step 2 defaults).
- Contrast checking available (any WCAG contrast tool; see [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md)).

## Procedure

1. **Name the single focal point.** Exactly one element per viewport gets highest weight: on landing heroes the primary CTA; on dashboards the headline KPI; on forms the submit action at the end of the scan. Two elements with equal max weight = broken hierarchy; demote one now.
2. **Fix the layout grid**: 12 columns, desktop gutter 24 px, tablet 20 px, mobile 4 columns with 16 px gutter; content max-width 1200–1440 px, page side padding 16 px mobile / 32 px desktop. Record these as tokens before placing content.
3. **Fix the spacing scale**: base unit 4 px, practical steps 4/8/12/16/24/32/48/64/96. Rule: intra-component padding uses small steps (8/12/16), between related components 24, between sections 48–96. Adjacent elements must always differ by a step — same padding everywhere reads as "no structure".
4. **Rank remaining elements with four levers** (strongest first, apply at least two per element): Size — adjacent levels differ ≥1.25× in area or ≥1.2× in font size; Contrast — focal ≥4.5:1, secondary text ≥4.5:1, de-emphasized ≥3:1 and at least one step lighter; Position — top-left start for action scanning, center for single-message heroes; Whitespace — the focal point gets 1.5–2× the surrounding padding.
5. **Choose the scan pattern**: Z-pattern for low-text pages (hero, landing, dashboard overview) — put logo top-left, primary action top-right and bottom-right; F-pattern for text-heavy pages (docs, listings, results) — put decisions at line starts, front-load headings. Never mix both on one page.
6. **Apply progressive disclosure**: show ≤7 primary items per level; move advanced/rare options behind "More", accordions, or step 2 of a wizard. Rule of thumb: 80% of sessions need ≤3 primary choices — if the top task requires seeing item #9, the disclosure is wrong.
7. **Run the squint test** (or blur the screenshot): you must still identify the focal point and the page's purpose. If the blur flattens everything, increase one lever on the focal element and one down-lever on the noisiest element.
8. **Audit spacing consistency**: every gap on the page maps to a scale step; off-scale values (e.g. 18 px, 30 px) get snapped up or down to the nearest step.
9. **Re-verify on mobile**: the focal point must survive at 375 px width — if it collapses, redesign stacking order so the focal element is first in DOM order.

### Quick visual analysis procedure (screenshot or code)

1. Squint or blur: what survives? Name it — that is the current focal point.
2. Count focal points: >1 dominant element confirms "cluttered"; 0 dominant elements confirms "flat".
3. Trace the scan path you actually took (2–3 s): does it hit the primary goal first? If no, reposition or upsize.
4. Measure contrast of focal vs surrounding (≥1 step apart on your scale).
5. Grep code for spacing values: list unique margin/padding numbers; off-scale values = inconsistency debt.
6. Prescribe: pick levers from step 4, in order size → contrast → whitespace → position; change at most 3 things, then re-test.

### Spacing scale reference (4/8 base)

| Step | px | Typical use |
|---|---|---|
| 1 | 4 | icon↔label, chip internal padding |
| 2 | 8 | intra-component (label↔input, list item padding) |
| 3 | 12 | compact component padding, tight grids |
| 4 | 16 | standard component padding, mobile gutter |
| 6 | 24 | between related components, desktop gutter |
| 8 | 32 | card padding, form section separation |
| 12 | 48 | between sections (tight rhythm) |
| 16 | 64 | between sections |
| 24 | 96 | between major page sections |

### Worked lever assignment (hero viewport)

1. Goal: trial signup. Focal = primary CTA button.
2. Size: CTA 48 px tall vs secondary links 40 px; headline clamp(2rem→2.5rem) vs subhead 1.25rem — adjacent levels ≥1.2×.
3. Contrast: CTA filled `action-primary-bg` (white text ≥4.5:1); secondary links border-only; tertiary help text one step lighter (≥4.5:1 maintained).
4. Position: CTA bottom-right end of Z-path; headline top-left start.
5. Whitespace: 24 px padding around CTA block; headline block 32 px above the fold line.
6. Squint test: only the filled button and the headline survive → correct.

## Decision guidance

| Symptom | Likely cause | First lever to pull |
|---|---|---|
| "Everything screams equally" | 2+ max-weight elements | Demote all but the goal-relevant one |
| "Nothing stands out" | Uniform sizes/contrast | Size step ≥1.25× on the focal element |
| "Feels cramped" | Padding <8 px everywhere | Whitespace: 24 px between components |
| "Users miss the CTA" | Position/contrast, not size | Move into Z end-point + ≥4.5:1 contrast |
| "Page feels busy" | >7 primary items | Progressive disclosure for items 8+ |
| "Mobile loses the message" | DOM order ≠ priority order | Reorder stack, focal first at 375 px |
| "Long page feels endless" | Uniform section rhythm | Alternate section spacing 48/96 px |

## Verification

- Exactly one focal point per viewport, confirmed by squint test.
- Every font-size ratio between adjacent hierarchy levels ≥1.2×.
- All gaps map to the 4/8 scale; a grep for px values finds zero off-scale numbers.
- Grid: content aligns to 12 columns (4 on mobile); gutters match the token set.
- Primary items per level ≤7; advanced controls disclosed behind a second step.
- Contrast ratios pass the accessibility thresholds (4.5:1 body, 3:1 large/UI).

## Failure handling

- Focal point contested by stakeholders: run a 5-second test (ux-research) with 10 people; the element named first wins; freeze for one release cycle.
- Dense data page cannot disclose anything (e.g. monitoring): switch to dashboard-design patterns (overview-then-detail) rather than forcing hiding.
- Whitespace budget conflicts with "above the fold" pressure: compress copy and images before compressing spacing; spacing <16 px between sections is a defect, not a compromise.
- Fix list exceeds 3 changes: re-rank by lever strength and defer the rest; partial hierarchy beats scattered tweaks.

## Limitations

- Scan-pattern rules (Z/F) are heuristics for Western left-to-right reading; RTL layouts mirror them.
- Squint analysis is perceptual and reviewer-dependent; pair with a 5-second test when stakes are high.
- The 12-column grid is a default, not a law — editorial layouts may justify 6 or 16 columns, but must state why.
- Progressive disclosure hides findability: anything disclosed must be reachable by search or persistent entry point.

## Completion criteria

- Focal point, grid, spacing scale, and lever assignments are recorded as tokens or a spec table.
- Squint test, spacing grep, and contrast check all pass.
- Mobile re-check passes at 375 px.
- Any deferred fixes are listed with owners; the layout is signed off for build.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for the shared layout and spacing conventions.
