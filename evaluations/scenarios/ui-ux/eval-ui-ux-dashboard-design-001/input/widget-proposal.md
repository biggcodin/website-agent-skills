# Atlas Marketing — "Marketing Hub" dashboard, v1 widget proposal

Author: marketing ops. Requested by the VP Marketing. This is the L0
(overview) screen — everything below is proposed for one page.

## Purpose and audience

- Purpose (draft wording on the ticket): "Give marketing a single
  place to see all our numbers."
- Audience: VP Marketing + 2 channel managers, Monday weekly review;
  one channel manager also checks most mornings.
- VP Marketing, from the kickoff email (quoted): "I want to be able to
  answer 'which campaigns do I scale or kill this week?' in one screen
  before my Monday standup."

## Data platform facts

- Warehouse refreshes hourly.
- Live event streams exist only for `session_start` and `signup_submit`.
- No targets set for any metric except spend (monthly budget cap).

## Proposed widgets (all on L0, in this order)

| # | Widget | Type | Refresh |
|---|--------|------|---------|
| W1 | Total impressions ever | big number | real-time |
| W2 | Total page views since launch | big number | real-time |
| W3 | Active users right now | big number | real-time |
| W4 | Email open rate — 38.2% this month | big number, no comparison | daily |
| W5 | MQL count — this month | big number, no comparison | daily |
| W6 | Sessions by channel — direct, organic search, paid search, social, email, referral, display, affiliate, other | pie chart, 9 slices | daily |
| W7 | Revenue by source attribution — 12 sources | donut chart, 12 slices | weekly |
| W8 | Sessions vs conversion rate, last 30 days | dual-axis line (sessions left, rate right) | daily |
| W9 | Signups by channel | bar chart, y-axis starts at 87 | daily |
| W10 | Pipeline health score, 0-100 | speedometer gauge | hourly |
| W11 | CPA by campaign | table, 22 rows, unsorted | daily |
| W12 | CTR trend — one line per campaign (11 campaigns) | line chart, legend on the right | daily |
| W13 | Spend by channel | stacked area, 7 series | daily |
| W14 | Landing-page bounce rate | histogram, bin rule not stated | daily |
| W15 | Social engagement by network | heatmap, rainbow color scale | hourly |
| W16 | Team utilization (4 analysts) | 3D exploded pie | weekly |

## Metric ownership and directions (documented where known)

- CPA / ROAS: owner = performance lead; direction documented (lower is
  better for CPA).
- CTR: owner = campaign managers; direction documented (higher better).
- Spend: owner = finance; monthly budget cap exists.
- Signups: direction documented (higher better); owner unassigned.
- Email open rate: owner = lifecycle lead; direction documented.
- Social engagement: owner = brand team; direction not documented.
- Total impressions ever / total page views / active users right now /
  team utilization: no owner, no documented direction, no decision
  attached ("nice to have on screen").
- MQL count: owner = growth lead; direction documented; used in the
  Monday review to decide follow-up workload.

## Known pain (from the VP's last review session)

- "I can never tell if a number is good or bad — just that it's there."
- "The Monday review takes 40 minutes and we still don't decide
  anything."
