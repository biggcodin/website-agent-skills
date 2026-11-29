# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:32:34Z_

---

## Decision question
Which campaigns do I scale or kill this week?

Every widget on this dashboard must directly help answer this question. Widgets that don't provide information to make a scaling/killing decision will be cut or relegated to detail pages.

## KPI scoring

| Metric | Decision changes? | Direction known? | Owner exists? | Score | Verdict |
|---|---|---|---|---|---|
| CPA by campaign | Yes — pause/scale | Yes (lower better) | Yes (performance lead) | 3/3 | Primary KPI |
| ROAS | Yes — scale/pause | Yes (higher better) | Yes (performance lead) | 3/3 | Primary KPI |
| CTR trend | Yes — optimize/kill | Yes (higher better) | Yes (campaign managers) | 3/3 | Primary KPI + sparkline |
| Spend by channel | Yes — reallocate | Yes (within budget) | Yes (finance) | 3/3 | Primary KPI |
| MQL count | Yes — follow-up workload | Yes (higher better) | Yes (growth lead) | 3/3 | Primary KPI |
| Email open rate | No — decision doesn't change | Yes (higher better) | Yes (lifecycle lead) | 1/3 | Demote to detail page |
| Active users right now | No — decision doesn't change | No | No | 0/3 | Cut |
| Total impressions ever | No — decision doesn't change | Yes | No | 1/3 | Cut |
| Total page views since launch | No — decision doesn't change | Yes | No | 1/3 | Cut |
| Sessions by channel | Partial — informs allocation | Yes | No | 1/3 | Context strip only |
| Revenue by source attribution | Partial — informs allocation | Yes | No | 1/3 | Context strip only |
| Sessions vs conversion rate | No — dual axis unreliable | No | No | 0/3 | Cut |
| Signups by channel | Partial — informs allocation | Yes | No | 1/3 | Context strip only |
| Pipeline health score | No — gauge doesn't inform | No | No | 0/3 | Cut |
| Landing-page bounce rate | Partial — informs optimization | No | No | 1/3 | Detail page |
| Social engagement by network | No — no decision attached | No | No | 0/3 | Cut |
| Team utilization | No — decision doesn't change | No | No | 0/3 | Cut |

## L0 layout

**Top band (KPI tiles - F-pattern layout):**
1. **CPA by campaign** (largest tile, top-left) - Current CPA + delta vs last week + sparkline (7 days)
2. **ROAS** (second largest, top-right) - Current ROAS + delta vs last week + sparkline (7 days)
3. **CTR trend** (third largest) - Average CTR + delta vs last week + sparkline (7 days)
4. **Spend by channel** (fourth) - Current spend + delta vs last week + sparkline (7 days)
5. **MQL count** (fifth) - Current MQLs + delta vs last week + sparkline (7 days)

**Middle band (supporting "why" charts):**
6. **Sessions by channel** - Horizontal bar chart (sorted by value) showing distribution
7. **Signups by channel** - Horizontal bar chart (sorted by value) showing distribution

**Detail band:**
- Table with campaign-level CPA, ROAS, and CTR (clickable for drill-down)

**Cut/Demote List:**
- **W1: Total impressions ever** - Cut
- **W2: Total page views since launch** - Cut
- **W3: Active users right now** - Cut
- **W4: Email open rate** - Demote to detail page
- **W5: MQL count** - Kept in top band
- **W6: Sessions by channel** - Kept in middle band
- **W7: Revenue by source attribution** - Cut (no decision impact)
- **W8: Sessions vs conversion rate** - Cut (dual axis)
- **W9: Signups by channel** - Kept in middle band
- **W10: Pipeline health score** - Cut (gauge anti-pattern)
- **W11: CPA by campaign** - Kept in top band (detail in table)
- **W12: CTR trend** - Kept in top band
- **W13: Spend by channel** - Kept in top band
- **W14: Landing-page bounce rate** - Demote to detail page
- **W15: Social engagement by network** - Cut
- **W16: Team utilization** - Cut

## Chart corrections

| Widget | Planted anti-pattern | Relationship to show | Corrected chart type |
|---|---|---|---|
| W6: Sessions by channel | Pie chart with 9 slices | Comparison across categories | Horizontal bar (sort by value, y-axis starts at 0) |
| W7: Revenue by source attribution | Donut chart with 12 slices | Part-to-whole >5 parts | Horizontal bar (aggregate to "other") |
| W8: Sessions vs conversion rate | Dual y-axes | Comparison over time | Two separate line charts sharing x-axis |
| W9: Signups by channel | Bar chart y-axis not starting at 0 | Comparison across categories | Horizontal bar (y-axis starts at 0) |
| W10: Pipeline health score | Speedometer gauge | Status against threshold | Big number + target (with threshold line) |
| W12: CTR trend | 11 lines in legend | Trend over time >6 series | Line chart with ≤6 series (aggregate others to "other") |
| W13: Spend by channel | Stacked area with 7 series | Composition over time >4 series | Stacked area (aggregate to 4 max series) |
| W14: Landing-page bounce rate | Histogram bin rule not stated | Distribution | Histogram with fixed bin rule in subtitle |
| W15: Social engagement by network | Rainbow color scale | Comparison | Sequential single-hue scale |
| W16: Team utilization | 3D exploded pie | Part-to-whole >5 parts | Horizontal bar (aggregate to "other") |

## Detail & states

**L1 Levels:**
- Campaign detail view: Shows CPA, ROAS, CTR trends for individual campaigns with drill-down from top band KPIs
- Channel detail view: Shows sessions and signups breakdown by channel with drill-down from middle band charts
- Preserves time range (default: last 7 days) and channel filters from parent view

**L2 Levels:**
- Raw data export for all metrics with same filters applied
- Campaign performance table with 22 rows (sortable by CPA, ROAS, CTR)
- Landing page performance with bounce rate metrics

**Refresh Cadence:**
- CPA, ROAS, CTR: Daily (matches decision cadence)
- Spend by channel: Hourly (matches platform capability)
- Sessions/Signups by channel: Daily (matches decision cadence)
- MQL count: Daily (matches decision cadence)

**State Definitions:**
- **No-data**: "No data for [time period/filter]" + "Adjust filter" button
- **Loading**: Skeleton matching final chart shape (no global spinner)
- **Stale**: Timestamp + "Refresh" button if data older than refresh SLA
- **Empty states**: "No campaigns match filters" + "Create campaign" CTA for campaign view
