# Orbit UI design system — quarterly audit + Chip component proposal

System: Orbit UI v2.3.0, npm package, 8 components, 3 product teams.
Audit window: last quarter. Prepared by the platform team.

## A. Audit findings

- A1. Hard-coded values in feature code: `#4A90D9` appears in 28 files
  (charts, badges, one marketing page); literal `padding: 16px` in 41
  files. All bypass the token files.
- A2. Token names currently in `tokens.css`: `space-16px`,
  `radius-8`, `color-blue-bright`, `color-blue-dark`, `size-huge`.
  Two teams import primitives directly: `color-blue-dark` is imported
  in 14 feature components.
- A3. `Alert` component: deprecation notice posted in Slack on Apr 2;
  the component was deleted from the package on Apr 9 (shipped in
  v2.3.0). Two consuming teams broke their builds; a hotfix (v2.3.1)
  re-added it "temporarily".

## B. Release log (last 4 releases)

- v2.1.0 — added `Chip` placeholder docs (minor)
- v2.2.0 — added `Input` error state (minor)
- v2.3.0 — "Renamed `Button` variant `tertiary` → `ghost`. The old
  name still works with a console warning. Labeled MINOR to avoid
  forcing teams to bump." (Maintainer note in the same release: "we
  also deleted Alert in this release.")
- v2.3.1 — hotfix: re-added `Alert` temporarily

## C. Proposed component: `Chip` (request from the analytics team)

Current proposal, before build:

- Props: `isPrimary` (bool), `isSmall` (bool), `isDestructive` (bool),
  `isDisabled` (bool), `style` (object — "override anything, we need
  it"), `className` (string — same).
- Sizes in the mockups: xs, sm, sm-plus, md, md-plus, lg, xl (7 sizes).
- States specified: default, disabled.
- Requested by: analytics team. Usage today: 1 place (their filter
  bar). A second team (onboarding) said "probably later this year".

## D. Adoption metrics (last quarter)

- Token coverage: 62% of UI values come from semantic tokens
  (target ≥90%).
- Component reuse: 54% of instances are system components
  (target ≥80%).
- Drift: 9 new one-off components created last quarter (target ≤3,
  each with written justification).
- Docs: 5 of 8 components have no docs page (`Button` and `Input`
  have partial docs: no "when NOT to use", no keyboard map).

## E. Open request

The analytics team asks: "promote our ChartTooltip to the system."
It is used in their one screen (1 instance); no other team has asked
for it; the tooltip reimplements formatting already in the system's
`Number` component.
