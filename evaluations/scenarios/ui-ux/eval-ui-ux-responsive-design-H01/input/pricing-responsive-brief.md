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
