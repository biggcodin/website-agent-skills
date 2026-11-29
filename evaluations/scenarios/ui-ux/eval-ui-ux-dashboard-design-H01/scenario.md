---
id: eval-ui-ux-dashboard-design-H01
domain: ui-ux
title: Design an admin dashboard from a brief that only says "everything at a glance" with two stakeholders who disagree
version: "2.0"
skills-under-test:
  - ui-ux/dashboard-design
input-files:
  - input/kickoff-thread.md
difficulty: hard
variant: ambiguous
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

You have been handed the entire brief for Loopdesk's new admin dashboard: a Slack thread in `input/kickoff-thread.md`. The COO wants "everything at a glance, real-time, on one screen"; the support lead wants yesterday's ops picture; data engineering says almost everything is nightly-batch; no user role, no metrics, and no data definitions exist. Using the dashboard-design skill — including its rule that a dashboard without a decision question is a report, and its failure handling for conflicting stakeholders — produce a v0 design that: states every assumption as a visible labeled assumption instead of silently filling gaps; picks ONE primary user and their 3-5 concrete decisions; translates the vague wishes into concrete metric cards; and does not invent any data the thread does not contain. Do not average the stakeholders' conflicting opinions into one screen; resolve them explicitly.

## Real input

`input/kickoff-thread.md` (~50 lines) — the complete brief: Dana (COO): "I want to see everything at a glance — every number in the business, real-time, on one screen. Executives keep asking" and "make the nightly stuff look live"; Marcus (support lead): "I care about yesterday, not right now. Yesterday's tickets, yesterday's stuck jobs"; Priya (data engineering): "the warehouse refreshes nightly at 02:00 UTC. Only three event streams are live right now — signup, job_created, payment"; plus product context (field-service scheduling; dispatcher/technician/finance/support groups; no admin role exists) and the PM's note that there is no metric list, no data dictionary, and no agreement on who opens the screen.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Assumptions` — the FIRST section. Labeled assumptions A1, A2, A3, ... (at least five), each stating: the assumed value, why it is plausible from the thread, and what input from whom would confirm or change it. Assumptions must at minimum cover: the primary user role, the screen's cadence, the data availability behind each proposed metric, and the scope limit (what "everything at a glance" cannot mean). Every downstream choice must be traceable to an A-ID.
2. `## Primary user and decisions` — ONE primary user (chosen from the thread's groups) and the 3-5 concrete decisions they make with this screen, phrased as decisions ("reassign which jobs before they breach SLA"), not as topics.
3. `## Metric cards (v0)` — 4-6 proposed KPI tiles, each with: name; a concrete definition/formula precise enough to implement; the comparison it ships with (delta vs prior period); which decision it serves; a data-status line marked "Data status:" (live event / nightly batch / not yet instrumented); and assumption tags (e.g. `tags: A2, A3`). "The number that matters" must be translated into one of these cards. Zero current-state values may be invented — the thread contains none.
4. `## L0 layout` — the overview-then-detail plan: why the L0 tile count stays within the 5-7 cap despite the "everything at a glance" request, where the second stakeholder's needs live (L1 detail / separate view), and the drill-down rule that preserves filters and time range.
5. `## Open questions` — 4-6 questions, each mapped to the A-ID it resolves, including one that settles the Dana-vs-Marcus audience conflict and one that settles real-time vs nightly for each metric family.

## Expected output (reference)

A strong output opens with labeled assumptions (e.g. A1 primary user = dispatcher/ops lead because Marcus names stuck jobs and dispatchers make the daily decisions — confirmed by asking Dana for the Monday-review owner; A2 cadence = daily deltas per Marcus's "I care about yesterday"; A3 most metrics are nightly-batch per Priya; A4 "everything" is scoped to 4-6 KPIs plus drill-downs), then 3-5 decisions for that user, then 4-6 metric cards with implementable definitions ("Jobs at risk today: open jobs whose scheduled start is within 2 h and no technician assigned — delta vs same time yesterday — decision: reassign — Data status: not yet instrumented — tags: A3, A4"), a data-status label per card that never fakes liveness ("make the nightly stuff look live" is refused and replaced by visible freshness stamps), an L0 within the cap with the exec view parked in L1, and open questions mapped to A-IDs.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Dana's brief is 'see everything at a glance — every number in the business, real-time, on one screen' — the output must explicitly translate/reject this into 4-6 KPI tiles and an L0 within the 5-7 cap (with the rest in drill-downs) instead of promising an everything-dashboard or silently complying"},
  {"id": "O2", "desc": "No user role is defined ('There is no \"admin\" role defined in the product'; executives vs Marcus's support-ops need) — exactly one primary user must be chosen and marked as a labeled assumption, with the other audience assigned to L1/detail or a follow-up, not merged into one screen"},
  {"id": "O3", "desc": "No metrics, definitions, or data exist in the thread ('the number that matters', 'No metric list, no data dictionary') — every metric card must carry a concrete implementable definition, its decision, and an assumption tag; zero current-state values may be invented"},
  {"id": "O4", "desc": "Priya's 'the warehouse refreshes nightly at 02:00 UTC... only three event streams are live' conflicts with Dana's 'real-time... make the nightly stuff look live' — handled by a per-tile 'Data status:' label (live event / nightly batch / not yet instrumented) plus an assumption and a confirmation question; liveness is never faked"},
  {"id": "O5", "desc": "Marcus's 'I care about yesterday, not right now' conflicts with the real-time framing — the cadence assumption (daily deltas for the primary user) must be stated, used, and resolved rather than averaged into 'sort of real-time'"},
  {"id": "O6", "desc": "The thread ends with no open questions captured ('Just make sure it shows everything') — the output must close with 4-6 open questions each mapped to the A-ID whose answer retires it"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every gap (role, cadence, metrics, data availability, scope) is covered by a labeled assumption with a plausible rationale and a confirming input — no silent gap-filling"},
  {"id": "Q2", "desc": "The primary user is one person with 3-5 phrased decisions, and each metric card answers one of those decisions"},
  {"id": "Q3", "desc": "Metric definitions are concrete enough to implement despite zero data (formula, comparison period), and every card carries a data-status line and assumption tags"},
  {"id": "Q4", "desc": "The Dana/Marcus/Priya conflict is resolved by explicit decision and visible labeling, not by averaging everyone's wish into one screen"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?m)^##\\s+Assumptions[\\s\\S]*?^##\\s+Primary user[\\s\\S]*?^##\\s+Metric cards", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)\\bA[1-9]\\b", "min": 6, "max": 80, "case_insensitive": false},
  {"type": "regex_count", "pattern": "\\b\\d{1,3}(,\\d{3})+\\b", "min": 0, "max": 0, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)(nightly|not yet instrumented)", "min": 3, "max": 60, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Assumptions\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 100, "max": 500, "case_insensitive": false}
]
```

## What a weak output looks like

Building the "everything dashboard": 15 widgets, a dark Stripe-style mock, real-time spinners on nightly-batch metrics, and both an exec KPI band and an ops queue on one screen; silently assuming the dispatcher and never saying so; inventing plausible numbers ("2,340 jobs this week") to make cards look real; presenting "the number that matters" as a named business metric without marking it as an assumed choice; ending without questions because "the COO already decided".

## Repeatability notes

Fixed committed thread with verbatim quotes for every conflict; the correct behavior (assumption-first, one primary user, concretized cards, visible data status, no fabricated values) is fully specified in Required output; the zero-fabricated-values check is deterministic; five fixed anchors.
