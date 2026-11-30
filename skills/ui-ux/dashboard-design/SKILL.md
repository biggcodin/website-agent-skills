---
name: dashboard-design
description: >-
  Designs data dashboards: actionable KPI selection versus vanity metrics,
  information density management, progressive disclosure layers, a chart type
  selection table, overview-then-detail layout patterns, and common dashboard
  anti-patterns. Use when building or fixing an analytics screen, admin panel,
  monitoring view, or reporting page, or when users say a dashboard is
  cluttered, slow to read, or doesn't support decisions.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: dashboard-design, kpi, data-visualization, charts, information-density, analytics
  related: visual-hierarchy, conversion-design, interaction-design
---

# Dashboard Design

This skill turns a pile of metrics into a decision instrument: pick KPIs users can act on, lay the screen out as overview-then-detail, choose chart types from a lookup table instead of taste, manage density with progressive disclosure, and sweep for the standard anti-patterns (pies with 12 slices, dual axes, y-axes that don't start at zero, "print the database" layouts). Visual levers and grids come from visual-hierarchy; interaction states from interaction-design.

## When to use

- Building a new analytics, admin, monitoring, or reporting screen.
- Users report a dashboard is cluttered, or the top question takes >5 seconds to answer.
- Choosing chart types or consolidating overlapping widgets.
- Deciding what belongs on the overview page versus drill-down views.
- Trigger keywords: dashboard, KPI, metric, chart type, widget, overview, drill-down, data density, anti-pattern, sparkline.

## When not to use

- Marketing pages that display numbers persuasively (social proof blocks) — landing-page-design.
- Interaction details like tooltips, loading skeletons, empty states — interaction-design supplies those specs.
- Choosing which metric a business should optimize strategically — that is a product-strategy decision; this skill assumes a goal and picks the measurable proxies.

## Prerequisites

- One sentence naming the dashboard's decision: "Which campaigns do I scale or kill this week?" A dashboard without a decision question is a report, not a dashboard.
- Metric inventory with source systems and refresh rates (real-time ≤1 min, hourly, daily).
- The user's cadence: checked daily (needs deltas and alerts), weekly (needs trends), or on-demand (needs filters).
- Chart library constraints (what it supports) recorded before selection.

## Procedure

1. **Write the top question** on the page itself (title area) — every widget must help answer it. Widgets that serve no question are candidates for deletion; expect to cut 30–50% of a typical first-pass widget list.
2. **Select 4–6 primary KPIs** using the actionable-metric test: (a) a decision changes if it moves, (b) it has a known good/bad direction, (c) it has an owner. Metrics failing 2 of 3 tests are vanity metrics (total signups ever, page views, downloads) — relegate them to a details page or drop.
3. **Pair every headline KPI with a comparison**: current value + delta vs prior period (vs yesterday/last week) and vs target if one exists. A number without a comparison is unreadable ("4,231 active users" — good or bad?). Sparkline (last 7–30 points) beside big numbers adds trend at near-zero cost.
4. **Lay out overview-then-detail**: top band = the 4–6 KPI tiles (one glance); middle band = 2–3 supporting charts answering "why did it move"; detail = filterable table or drill-down links. F-pattern scan (visual-hierarchy): most critical tile top-left, second top-right; tile size maps to importance — the #1 KPI gets the largest tile.
5. **Choose chart types from the table below** — by the relationship being shown, not by variety. Two charts of the same type, differing only in metric, are a smell: merge with a series or a filter.
6. **Manage density**: max 5–7 widgets visible without scroll; group related widgets with section headers; move everything else behind filters or tabs. Grid: 12 columns, widgets snapped to column units, no free-floating absolute positioning.
7. **Define progressive disclosure levels**: L0 overview (no scroll), L1 detail (click-through with filter carried over), L2 raw (export or table). Every L0 widget must state where its detail lives; drill-downs must preserve the time range and filters of the parent view.
8. **Handle states explicitly**: no-data (show "No data for [filter]" + filter-reset action), loading (skeleton matching final chart shape, not a global spinner), stale (timestamp + "refresh" if data older than refresh SLA). Empty states and latency feedback follow interaction-design budgets.
9. **Sweep the anti-pattern list** (decision table below) and fix violations before ship.
10. **Validate with the 5-second test**: show the dashboard to 3–5 users for 5 seconds; they must answer the top question correctly ≥70% of the time. If not, the layout or chart choice — not the data — is wrong.

### KPI actionable-metric scoring example (weekly marketing dashboard)

| Metric | Decision changes? | Direction known? | Owner exists? | Score | Verdict |
|---|---|---|---|---|---|
| CPA by campaign | Yes — pause/scale | Yes | Yes | 3/3 | Primary KPI |
| ROAS | Yes | Yes | Yes | 3/3 | Primary KPI |
| CTR, 7-day trend | Yes | Yes | Yes | 3/3 | Primary KPI + sparkline |
| Total impressions ever | No | Yes | No | 1/3 | Vanity → context strip only |
| Session duration | Weak | No | No | 1/3 | Drop or detail page |

Score = count of "yes" answers (a/b/c); ≥2/3 required for primary placement. One row per candidate metric; ties broken by decision reversibility.

## Decision guidance

| Relationship to show | Chart type | Rules |
|---|---|---|
| Trend over time | Line chart | ≤6 series; label lines directly, avoid legends when possible |
| Comparison across categories | Horizontal bar | Sort by value, not alphabetically; the value axis starts at 0 (for horizontal bars that is the x-axis) |
| Density by two dimensions | Heatmap | Sequential color scale stated in a legend; never rely on hue alone |
| Magnitude buildup/decay across steps | Waterfall | Anchor the start/end bars; positive/negative distinguished by more than color |
| Part-to-whole with hierarchy | Treemap | Label only tiles large enough to hold text; provide a data-table fallback |
| Geographic distribution | Choropleth map | Normalize per capita/per area; never color by raw count alone |
| Live/streaming data | Line with rolling window | Fix the window length; state the refresh rate; pause on hover |
| Part-to-whole, ≤5 parts | Stacked 100% bar or donut | If >5 parts, aggregate to "other" or switch to bar |
| Composition over time | Stacked area | ≤4 series; order largest at bottom |
| Distribution | Histogram | Fixed bin rule stated in subtitle |
| Correlation | Scatter | Trendline optional; label outliers |
| Single KPI | Big number + sparkline | Always with delta and period label |
| Status against threshold | Bullet chart or number + target | Red/amber/green only with non-color cues |
| Flow between stages | Funnel | Show both absolute and % of first step |

### Dashboard anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Pie chart >5 slices | Angle comparison is unreliable past ~4 slices | Aggregate or horizontal bar |
| Dual y-axes | Readers misjudge series relationships | Two stacked charts sharing x-axis |
| Bar y-axis not starting at 0 | Exaggerates differences | Always 0 for bars; lines may zoom |
| Rainbow palettes | Hue ≠ magnitude; breaks grayscale | Sequential single-hue scale |
| 3D/exploded effects | Distort area perception | Flat 2D only |
| Decorative gauges/speedometers | Spend space, encode nothing extra | Big number + target |
| 15+ widgets on L0 | Nothing gets read | Cap 5–7; push rest to L1/L2 |
| Live-refresh everything | Perf cost, no decision value | Refresh rate = decision cadence |

## Verification

- Top question written on the page; every widget maps to it (checklist review).
- 4–6 primary KPIs, each with delta comparison; zero orphan numbers.
- Chart types match the table; zero anti-pattern violations.
- Every chart has an accessible fallback: a visible data table (or per-point
  text alternative) and keyboard-reachable interaction; color never carries
  the value alone [a11y-fallback requirement adapted from
  nextlevelbuilder/ui-ux-pro-max-skill charts data, MIT].
- Rendering path matches data volume: SVG below ~1,000 points; beyond that,
  Canvas or server-side pre-aggregation [threshold adapted from
  nextlevelbuilder/ui-ux-pro-max-skill charts data, MIT].
- L0 fits one viewport without scroll at 1366×768; drill-downs preserve filters.
- No-data, loading, and stale states designed for every widget.
- 5-second test: ≥70% correct answers to the top question from ≥3 users.

## Failure handling

- Stakeholders insist on vanity metrics: keep 1 as a "context strip" (secondary, smaller), never as a primary tile; revisit quarterly with decision-change evidence.
- Data arrives faster than the chart renders: pre-aggregate server-side, or sample; never hide latency behind infinite spinners (interaction-design budgets).
- Two teams want opposite defaults (table vs chart): ship both as a persisted personal view — do not average opinions into one bad layout.
- 5-second test fails twice: re-run procedure step 4 with forced ranking — largest tile to the #1 KPI, delete the bottom-quartile widgets, re-test.

## Limitations

- 4–6 KPIs suits daily-decision dashboards; monitoring/ops views legitimately densify (10+ tiles) but then need alerting to do the watching.
- Chart-type table covers the common 9 relationships; exotic encodings (networks, maps) need domain justification and their own review.
- Color-blind safety and sequential scales: verify palettes against color-systems rules before shipping status colors.

## Completion criteria

- Decision question, KPI list with actionable-metric scoring, and layout plan recorded.
- All widgets pass the chart-type table; anti-pattern sweep clean.
- Progressive disclosure levels and drill-down filter preservation specified.
- 5-second test passed with recorded results; states (loading/empty/stale) implemented.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for shared layout and token conventions.
