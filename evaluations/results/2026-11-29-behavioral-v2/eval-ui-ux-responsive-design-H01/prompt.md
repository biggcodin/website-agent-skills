# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/responsive-design
```markdown
---
name: responsive-design
description: >-
  Applies a mobile-first responsive method: deriving breakpoints from content
  instead of devices, fluid grids and fluid type, container queries, touch
  target sizing, and diagnosing common failure patterns such as horizontal
  scroll, cramped controls, and hover-gated content. Use when a page or
  component must work across viewport sizes, when mobile issues are reported,
  or when planning layout behavior before implementation.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: responsive-design, mobile-first, breakpoints, fluid-grids, container-queries, touch-targets
  related: interaction-design, landing-page-design, dashboard-design
---

# Responsive Design

This skill produces responsive behavior deliberately rather than by device-list folklore: start from a 320 px minimum, write mobile styles first, add breakpoints only when content breaks, size type and spacing fluidly, scope component-level adaptation with container queries, and test against a named failure-pattern checklist (horizontal scroll, cramped touch targets, hover-gated content). Interaction details like hover states and validation belong to interaction-design; dashboard layout specifics to dashboard-design.

## When to use

- Before implementing any page, template, or reusable component.
- Mobile bugs reported: overflow, squished tables, unreachable buttons.
- Choosing between breakpoint media queries, fluid units, or container queries.
- Reviewing a responsive implementation for the standard failure patterns.
- Trigger keywords: responsive, mobile-first, breakpoint, viewport, fluid grid, fluid type, container query, touch target, horizontal scroll, media query, clamp.

## When not to use

- Defining hover/focus/press behavior and feedback timing — interaction-design.
- Pure type-scale construction — typography-systems (this skill consumes its clamp outputs).
- Reordering content priority across a funnel — landing-page-design.

## Prerequisites

- Content inventory for the template: what must survive at 320 px (usually: one primary message + one primary action).
- Grid/spacing tokens from visual-hierarchy (12-col desktop, 4-col mobile, 16/24 px gutters).
- Browser devtools with device emulation, or rendered screenshots at 320/375/768/1024/1440 px.
- A test device or emulator with real touch (emulation hides hover/tap mismatches).

## Procedure

1. **Write mobile styles first** (320 px): single column, full-width fluid blocks, stacked navigation. Every rule written at desktop and "shrunk" later produces override debt — write the base case small.
2. **Derive breakpoints from content, not devices**: open the widest mobile design, increase viewport width until the layout breaks (text measure >75 ch, awkward 2-column gaps, images oversized); add a breakpoint exactly there. Typical outcomes land near 480/640/768/1024/1280 px — treat those as candidates to verify, never as a recipe to paste. Cap the set at ≤5 breakpoints; more than 5 signals fluid units should be doing the work.
3. **Build the fluid grid**: `grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr))` pattern for card content; explicit 12-col grid only ≥1024 px. Gutters 16 px mobile, 24 px ≥768 px. Content max-width 1200–1440 px with `margin-inline: auto`.
4. **Make type and spacing fluid**: consume typography-systems clamp() steps for headings and ≥1.5rem body text; scale section padding with `clamp(1rem, 4vw, 3rem)`. Never change font-size per breakpoint by hand — one clamp per role.
5. **Use container queries for components** that appear in multiple contexts (cards, widgets, embeds): `container-type: inline-size` on the wrapper, `@container (min-width: 28rem)` for the wide variant. Rule: viewport media queries for page templates; container queries for anything reusable that must adapt to its slot, not the screen.
6. **Size for touch**: minimum target 44×44 px (24×24 px is the bare WCAG 2.2 floor — use 44 as the product standard); spacing between adjacent targets ≥8 px; make hover-only affordances tap-accessible: pair `:hover` with `:focus-within`, or convert to tap-to-open on coarse pointers (`@media (pointer: coarse)`).
7. **Tame media and tables**: images/video `max-width: 100%` + `height: auto`; use `aspect-ratio` to prevent layout shift; wide data tables get `overflow-x: auto` wrappers or card-collapse at ≤640 px; never let third-party embeds set fixed widths.
8. **Handle navigation**: ≤5 items can stay visible; more gets a disclosure at mobile; hamburger menus must open ≥90% of viewport height content instantly (no animated drawer >300 ms hiding the nav from first paint).
9. **Run the failure-pattern sweep** (the decision table below) at 320/375/768/1024/1440 px: each pattern is a checklist row with a pass/fail.
10. **Record the responsive contract** per template: min width supported (320 px), breakpoint list with the reason each exists, container-query components list, and the touch-target rule applied.

### Common failure patterns and fixes

| Pattern | Symptom | Fix |
|---|---|---|
| Horizontal scroll | Page wider than viewport at 320 px | Find the widest fixed element: `max-width: 100%`, `min-width: 0` on grid/flex children, `overflow-wrap: anywhere` on long strings |
| Cramped touch targets | Adjacent links <44 px, mis-taps on mobile | Enlarge padding not font; ≥8 px gap; coalesce duplicate targets |
| Hover-gated content | Tooltips/menus unreachable on touch | `:focus-within` pairing or tap-to-open via `pointer: coarse` |
| Fixed-width media | Images overflow or leave dead space | `max-width: 100%`, `aspect-ratio`, `srcset`/`sizes` |
| Squished tables | 8-column table at 375 px | Scroll wrapper or card collapse ≤640 px |
| Stacked buttons off-screen | Primary CTA below fold on mobile | Reorder DOM priority, sticky action bar if needed |
| Text orphaning | 1-word last lines at mid widths | Adjust measure with `max-width: 60ch` or `text-wrap: balance` on headings |

### Breakpoint derivation worked example

Template: pricing page with 3 price cards + comparison table.
1. 320 px: cards stack vertically; table collapses to cards (base styles).
2. Widen to 480 px: layout holds; only padding increases. No breakpoint.
3. 640 px: 2 cards fit side-by-side but the third wraps below — broken. First breakpoint: 3-up grid at ≥720 px.
4. Widen: comparison table becomes legible as a real table only ≥1024 px. Second breakpoint: 12-col grid at ≥1024 px.
5. Result: breakpoint set {720, 1024}, each with a recorded reason. No device names in the codebase.

### Verification matrix template

| Width | No h-scroll | Targets ≥44 px | Type via clamp | Media contained | Hover equivalents |
|---|---|---|---|---|---|
| 320 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 375 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 768 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 1024 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 1440 px | ☐ | ☐ | ☐ | ☐ | ☐ |

Pointer/hover adaptation snippet:

```css
@media (hover: none) and (pointer: coarse) {
  .tooltip-trigger { /* tap-to-open styles instead of hover */ }
}
```

## Decision guidance

| Situation | Technique | Rationale |
|---|---|---|
| Page template layout changes | Media query breakpoint | Structural, page-level reflow |
| Reusable component adapts to its slot | Container query | Adapts to context, not device |
| Font sizes, spacing rhythm | Fluid clamp()/vw units | Smooth scaling, zero breakpoint debt |
| Card/panel grids | `auto-fit` + `minmax(min(100%, X), 1fr)` | Wraps naturally without breakpoints |
| Hover-gated behavior on touch | `@media (pointer: coarse)` override | Input capability, not width |
| Sticky elements with browser chrome | `dvh` units / height queries | Dynamic chrome affects height |
| Anything else "device-specific" | Reframe as content need | Device lists are unmaintainable |

Rule of thumb per template: fluid units first, container queries for reusable pieces, and ≤5 breakpoints for structural changes only — each with a recorded reason.

## Verification

- No horizontal scroll at 320 px (the strictest test): `document.documentElement.scrollWidth <= innerWidth` or devtools overflow highlight.
- All interactive targets ≥44×44 px with ≥8 px separation (measure, don't eyeball).
- Type verified via clamp at 320/768/1200 px — no per-breakpoint font-size overrides exist in the code (grep `@media` for `font-size`).
- Every reusable component either has container queries or documented reason why viewport-based is correct.
- Hover-dependent interactions all have keyboard/touch equivalents (tab through the page).
- Images/tables pass the sweep table at all five test widths.

## Failure handling

- Overflow hunt fails: bisect with devtools element overflow markers top-down; the usual culprits are `white-space: nowrap`, fixed `width:` values, and `min-width` on flex children.
- Breakpoint count climbing past 5: replace the middle breakpoints with fluid units/clamp; breakpoints should handle structural change only.
- Container queries unsupported in a legacy target: keep media-query fallback behind `@supports (container-type: inline-size)`.
- Stakeholders demand device-specific pixel parity: reframe acceptance as "no failure patterns at 320–1440 px" — device-pixel parity is unmaintainable and unverifiable.

## Limitations

- 320 px minimum covers current mainstream phones; foldables and unusual aspect ratios need explicit spot checks, not assumptions.
- Container queries adapt to width only; height-based adaptation (e.g. sticky panels) still needs viewport queries or JS.
- Emulation misses real touch latency, safe-area insets (`env(safe-area-inset-*)`), and dynamic viewport height (`dvh`) — final pass on one real device is mandatory.

## Completion criteria

- Responsive contract recorded (min width, breakpoints + reasons, container-query list).
- Failure-pattern sweep passes at all five widths with dated evidence (screenshots or test run).
- No media-query font-size overrides; touch targets verified.
- One real-device pass completed (iOS Safari and/or Android Chrome) with issues fixed or filed.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for shared layout tokens and [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md) for target-size floors.

```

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

## Input

### File: input/pricing-responsive-brief.md
```
# Responsive brief — Ledgerline pricing page (Q1 launch)

Prepared by: Jonah Petersen (PM) · 2025-11-18 · Launch: 2025-12-01
Owner: pricing squad. Decision needed by: 2025-11-24 (sprint planning).

## Background

The current pricing page ships a 980px-wide comparison table, a 3-up plan
card grid, and a hero screenshot rendered at a fixed 1180px. Support
received 9 "I can't see the plans on my phone" tickets in October. Mobile
users who reach the comparison section bounce at 52%. This redesign must
fix mobile without losing the sales story.

## Requirements on the table

### R1 — Marketing (source: Vera Lindqvist, VP Marketing, 2025-11-18)

> "The comparison table must show all 8 columns at once on every device.
> No 'view full table' buttons, no collapsed cards — sales prospects
> compare plans side by side, and our 2023 A/B test showed side-by-side
> compare lifts demo bookings 12%. Marketing signs off only if no column
> is hidden at ANY width."

### R2 — Engineering acceptance criteria (source: platform guild, 2025-11-10)

> "Zero horizontal scroll at a 320 px viewport. All interactive targets
> ≥44×44 px with ≥8 px separation. The page must pass the standard sweep
> at 320 / 375 / 768 / 1024 / 1440 px."

### R3 — Design ops (source: Nadia Okafor, design systems lead, 2025-11-04)

> "All pricing artboards are delivered as fixed 1440 px frames and dev
> must match them 1:1. We do not produce 375 px artboards for marketing
> pages."

## Traffic data (last 30 days, pricing page sessions, n = 61,400)

| Viewport class | Share of sessions | Notes |
|---|---|---|
| ≤480 px (phones) | 68% | median device width 390 px |
| 481–1024 px | 14% | mostly tablets and small laptops |
| >1024 px | 18% | desktop |

Demo bookings: 6.1% of phone sessions vs 9.4% of desktop sessions.

## Comparison table column inventory (redesigned table, 8 columns)

| # | Column | Content example | Measured min legible width* |
|---|---|---|---|
| 1 | Plan name | "Growth" | 96 px |
| 2 | Monthly price | "$29 / mo" | 88 px |
| 3 | Invoices per month | "Unlimited" | 88 px |
| 4 | Seats included | "5" | 64 px |
| 5 | Bank feeds | "Included" | 88 px |
| 6 | API access | "Add-on" | 88 px |
| 7 | Support SLA | "4 h response" | 96 px |
| 8 | Audit log | "90 days" | 88 px |

* measured on staging at 13px cell text; below these widths cell text
  wraps to 3+ lines or clips. Sum of minimums: 696 px, plus 7 column
  gutters at 12 px = 780 px total for a comfortable side-by-side render.

## Page chrome constraints

- Page side padding is 16 px per side below 768 px (design tokens).
- A 360 px phone therefore offers 328 px of usable content width, and a
  390 px median phone offers 358 px.
- 328 px ÷ 8 columns = 41 px per column — under half the measured 88 px
  minimum legible width.
- Options already rejected by engineering: zoom-out viewport meta (fails
  WCAG 1.4.4 reflow), landscape lock (app-store rejection risk).

## Available component

- The design-system library ships a "CompareCards" pattern (collapsed
  per-plan cards with an expandable "Compare all 8 attributes" panel,
  line of visibility between summary and detail). It has been in
  production on the Fieldbook plans page since 2024.

## Open question for this review

R1 and R2 cannot both hold on a 360 px phone: a side-by-side 8-column
render needs ~780 px, and the 328 px usable width would give 41 px per
column. Decide which requirement moves, at which widths, and record the
decision so marketing, design, and engineering all sign the same document
before 2025-11-24.

```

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

