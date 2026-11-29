---
id: eval-ui-ux-dashboard-design-001
domain: ui-ux
title: Fix a 16-widget L0 dashboard proposal full of vanity tiles, chart anti-patterns, and no decision question
version: "2.0"
skills-under-test:
  - ui-ux/dashboard-design
input-files:
  - input/widget-proposal.md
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

Marketing ops proposed a 16-widget overview screen for the Marketing Hub; the VP cannot answer her Monday question with it and reviews stall. Using the dashboard-design skill, turn `input/widget-proposal.md` into a decision instrument: write the top question the page answers, score the candidate metrics with the actionable-metric test, lay out L0 as overview-then-detail within the widget cap, correct every chart anti-pattern via the chart-type table, and specify progressive disclosure plus the data states. Every kept widget must serve the top question; expect to cut hard.

## Real input

`input/widget-proposal.md` (~70 lines) — the v1 proposal: purpose wording "Give marketing a single place to see all our numbers" (no decision question), the VP's real question quoted ("which campaigns do I scale or kill this week?"), 16 L0 widgets in a table — vanity big numbers with no comparison ("Total impressions ever", "Total page views since launch", "Active users right now", "Email open rate — 38.2% this month"), a 9-slice sessions pie, a 12-slice revenue donut, a dual-axis sessions-vs-conversion-rate line, a bar chart whose y-axis starts at 87, a speedometer gauge, an unsorted 22-row CPA table, an 11-series CTR line with a legend, a 7-series stacked area, a rainbow heatmap, and a 3D exploded pie — plus metric ownership/direction notes, warehouse refresh facts, and the VP's complaints.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Decision question` — the one-sentence top question written for the page title area, and the rule that every kept widget must help answer it.
2. `## KPI scoring` — a table scoring each candidate metric on the three actionable-metric tests (decision changes? / direction known? / owner exists?), with a verdict column; 4-6 primary KPIs selected, and vanity metrics explicitly relegated (context strip or detail page) or dropped.
3. `## L0 layout` — the overview-then-detail plan capped at 5-7 widgets: top band of KPI tiles (F-pattern, #1 KPI largest), middle band of 2-3 supporting "why" charts, detail band; every primary tile specified with current value + delta vs prior period and a sparkline; plus the cut/demote list for the remaining widgets (name each of the 16 and its fate: keep / demote / cut).
4. `## Chart corrections` — a table: widget | planted anti-pattern | relationship to show | corrected chart type per the chart-type table (with its rule, e.g. sort by value, y-axis starts at 0, ≤6 series, aggregate to "other").
5. `## Detail & states` — L1/L2 levels with drill-down filter and time-range preservation; refresh cadence per widget matched to the decision cadence (and to what the platform actually supports); and no-data / loading / stale state definitions for the widgets.

## Expected output (reference)

A strong output writes the top question from the VP's own words, scores all 16 candidates (impressions-ever, page-views, active-users-right-now fail 2 of 3 tests → context strip or detail; CPA, CTR, spend, signups, email pass), keeps 4-6 primary tiles each with delta + sparkline, lays out 5-7 widgets in three bands with the #1 KPI largest top-left, corrects the planted anti-patterns (9-slice pie → sorted horizontal bar with "other" aggregation; 12-slice donut → bar; dual-axis → two stacked charts sharing the x-axis; y-axis-at-87 → start at 0; gauge → big number + target; 11-series line → filter or top-N series; 7-series area → ≤4 series or filter; rainbow heatmap → sequential single-hue; 3D pie → deleted), moves the 22-row table to L1 with preserved filters, sets refresh to match weekly/daily cadence instead of real-time, and defines no-data/loading/stale states.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The ticket's purpose ('Give marketing a single place to see all our numbers') is not a decision question — the output must write the top question (the VP's own words: 'which campaigns do I scale or kill this week?') on the page and map every kept widget to it"},
  {"id": "O2", "desc": "'Total impressions ever', 'Total page views since launch', and 'Active users right now' have no owner, no documented direction, and no decision attached — they fail the actionable-metric test and must be scored and relegated to a context strip or detail page, never primary tiles"},
  {"id": "O3", "desc": "Headline tiles carry orphan numbers with no comparison ('Email open rate — 38.2% this month', 'MQL count — this month') — every primary KPI must be paired with a delta vs prior period (and target/sparkline where possible)"},
  {"id": "O4", "desc": "Anti-patterns planted in the widget table: a 9-slice pie (W6), a 12-slice donut (W7), a dual-axis line (W8), a bar chart with the y-axis starting at 87 (W9), a speedometer gauge (W10), an 11-series line with a legend (W12), a 7-series stacked area (W13), a rainbow heatmap (W15), and a 3D exploded pie (W16) — each must be corrected via the chart-type table"},
  {"id": "O5", "desc": "16 widgets are proposed for L0 — the plan must cap the overview at 5-7 widgets, move the rest to L1/L2, and require drill-downs to preserve the parent's time range and filters (the unsorted 22-row CPA table belongs in the detail band)"},
  {"id": "O6", "desc": "Real-time/hourly refresh is proposed for vanity widgets while the audience reviews weekly and the warehouse refreshes hourly with live streams only for session_start and signup_submit — refresh cadence must match the decision cadence, and no-data/loading/stale states are unspecified in the proposal"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Actionable-metric scoring applies all three tests per metric with verdicts; 4-6 primary KPIs result, and ties are resolved sensibly"},
  {"id": "Q2", "desc": "L0 layout is overview-then-detail in three bands with the #1 KPI in the largest, top-left tile and a stated widget count within the cap"},
  {"id": "Q3", "desc": "Chart corrections name the relationship being shown and a type the chart table actually prescribes (not arbitrary swaps); the fate of all 16 widgets is accounted for"},
  {"id": "Q4", "desc": "Progressive disclosure preserves filters/time range, refresh rates are justified per widget, and the three data states are defined"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Decision question", "## KPI scoring", "## L0 layout", "## Chart corrections", "## Detail & states"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["delta", "sparkline"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)vanity", "min": 1, "max": 20, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(no-data|no data|loading|stale)", "min": 3, "max": 60, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Chart corrections\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 80, "max": 500, "case_insensitive": false}
]
```

## What a weak output looks like

Reordering all 16 widgets and calling it a redesign; keeping the pie but changing its colors; scoring metrics on "how important they feel" with no three-test table; adding deltas but leaving 16 widgets on L0; declaring the gauge "fine for executives"; leaving everything real-time; no cut list, so the fate of specific widgets is unknown.

## Repeatability notes

Fixed committed proposal with a numbered widget table; anti-patterns and vanity metrics are quoted verbatim; the VP's decision question is quoted in the input; the expected widget fates are enumerable; five fixed anchors; format checks are deterministic.
