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
7. **Tame media and tables**: images/video `max-width: 100%` + `height: auto`; use `aspect-ratio` to prevent layout shift; wide data tables get `overflow-x: auto` wrappers or card-collapse at ≤640 px; never let third-party embeds set fixed widths. Full-bleed elements on notched/rounded devices get safe-area padding: `padding: env(safe-area-inset-*)` — a build requirement, not an emulation footnote.
8. **Handle navigation**: ≤5 items can stay visible; more gets a disclosure at mobile; hamburger menus must open ≥90% of viewport height content instantly (no animated drawer >300 ms hiding the nav from first paint).
9. **Run the failure-pattern sweep** (the decision table below) at 320/375/768/1024/1440 px: each pattern is a checklist row with a pass/fail.
10. **Record the responsive contract** per template: min width supported (320 px), breakpoint list with the reason each exists, container-query components list, and the touch-target rule applied.

### Common failure patterns and fixes

| Pattern | Symptom | Fix |
|---|---|---|
| Horizontal scroll | Page wider than viewport at 320 px | Find the widest fixed element: `max-width: 100%`, `min-width: 0` on grid/flex children, `overflow-wrap: anywhere` on long strings |
| Cramped touch targets | Adjacent links <44 px, mis-taps on mobile | Enlarge padding not font; ≥8 px gap; coalesce duplicate targets |
| Tap delay / double-tap zoom misfires on iOS | Browser waits to disambiguate double-tap | `touch-action: manipulation` on interactive elements |
| Page scrolls/jitters behind fixed drawers and sheets | Underlying document scroll not contained | `overscroll-behavior: contain` on the drawer/scrim |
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
