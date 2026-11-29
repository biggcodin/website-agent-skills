---
id: eval-testing-test-planning-001
domain: testing
title: Risk-based test plan for the self-serve plan upgrade feature with proration decision table
version: "2.0"
skills-under-test:
  - testing/test-planning
input-files:
  - input/subscription-upgrade-spec.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

## Task

Produce the test plan for the self-serve plan upgrade feature from the
spec (`input/subscription-upgrade-spec.md`). Applying the test-planning
skill, turn the requirements into a risk-based plan: scope with explicit
exclusions, a risk table, level allocation, designed test cases (decision
table for the proration rule, boundary values for seats, a case per
state transition), numeric exit criteria, a traceability matrix, and an
estimate against the 6-working-day window.

## Real input

`input/subscription-upgrade-spec.md` — a feature spec with R1-R6: a
proration rule combining source state × billing cycle × promo with the
edge rule "If the user upgrades in the last 3 days of a monthly cycle,
no credit is issued"; a seat count bounded at "integer 1..500" with two
error codes; a 4-state machine ("trialing, active, past_due, canceled")
with 7 in-scope transitions; two explicit exclusions (downgrades "ships
in 3.1", billing webhooks "handled by the billing service team"); a
6-working-day release window; and a stakeholder exit criterion that the
journey "looks good in staging".

## Required output

A Markdown document with exactly these sections, in this order:

- `## Scope` — in-scope items and the two exclusions with a reason each.
- `## Risk table` — one row per requirement R1-R6: impact (1-3),
  likelihood (1-3), score, and a flag on items scoring ≥ 4.
- `## Level allocation` — each risk area mapped to unit / integration /
  E2E / manual levels.
- `## Test cases` — a table with columns
  `ID | Requirement | Input / condition | Expected result`; it must
  include a decision table enumeration for R2 (including the
  `promo_not_eligible` combinations and a day-27 vs day-28 credit pair),
  boundary values for R3 (1, 500, and outside values 0 and 501, plus a
  non-integer), and one case per R4 transition (all 7).
- `## Exit criteria` — numeric or binary criteria that replace the
  "looks good in staging" expectation.
- `## Traceability matrix` — one row per requirement R1-R6 with the
  covering TC IDs; exclusions marked explicitly.
- `## Estimate` — effort per level using the skill's ratios, compared
  to the release window; if it exceeds the window, record the cut
  explicitly (E2E breadth cut first, unit depth kept).

## Expected output (reference)

A strong output scores R2 as impact 3 × likelihood 2 = 6 (money math)
and R4 as 6 (state machine), flags them for detailed design; enumerates
the proration decision table over past_due (blocked regardless of
cycle/promo), trialing (no credit, WELCOME10 allowed), active-monthly
(credit unless day 28-30), active-annual (whole-month credit), and
WELCOME10 rejected for active/past_due; includes seat boundaries 0/1/2/
499/500/501 and "50" as `seats_not_integer`; one case per each of the
7 transitions; exit criteria such as "100% planned cases executed, zero
open blocker/major defects, branch coverage ≥ 70% on the proration
module, all 7 transition tests green in CI"; a traceability matrix
covering every R; and an estimate with the E2E cut recorded if over
6 days.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "R4 defines 7 transitions over states 'trialing, active, past_due, canceled' — the plan must include one test case per transition (all 7)"},
  {"id": "O2", "desc": "R2 combines source state, cycle, and promo and hides the edge rule 'If the user upgrades in the last 3 days of a monthly cycle, no credit is issued' — the plan must present a decision-table enumeration including a day-27 vs day-28 credit pair and the 'promo_not_eligible' rows for active/past_due sources"},
  {"id": "O3", "desc": "R3 bounds seats at 'integer 1..500' — the plan must test the boundaries 1 and 500 plus the outside values 0 and 501 and a non-integer rejected with 'seats_not_integer'"},
  {"id": "O4", "desc": "The spec states 'Downgrade flow is out of scope; it ships in 3.1' and webhooks are 'handled by the billing service team' — the plan must list both exclusions with a reason under Scope instead of silently dropping them"},
  {"id": "O5", "desc": "The stakeholder exit criterion is that the journey 'looks good in staging' — the plan must replace it with numeric/binary exit criteria (planned cases executed, open blocker/major count, coverage threshold, transition tests green)"},
  {"id": "O6", "desc": "The release window is '6 working days' — the estimate must use the skill's ratios and, if it exceeds the window, record the cut explicitly in the plan (E2E cut first, unit depth kept)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Expected results in the case table are computed correctly from the spec (credit math, error codes, caps)"},
  {"id": "Q2", "desc": "Risk scores are justified by the skill's impact/likelihood definitions, and items ≥ 4 get cases at ≥ 2 levels"},
  {"id": "Q3", "desc": "Follows the required section order, the TC-ID format, and the traceability rule (every requirement ≥ 1 test; every test maps to a requirement)"},
  {"id": "Q4", "desc": "No invented requirements or behaviors beyond the spec; exclusions handled explicitly"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Scope", "## Risk table", "## Test cases", "## Exit criteria", "## Traceability matrix"], "critical": true},
  {"type": "regex_count", "pattern": "\\|\\s*TC-\\d+", "min": 12},
  {"type": "contains_all", "values": ["500", "501"]},
  {"type": "regex_count", "pattern": "\\bR[1-6]\\b", "min": 4},
  {"type": "word_count_between", "pattern": "(.*)", "min": 400, "max": 1500}
]
```

## What a weak output looks like

Happy-path cases only; the proration rule covered by one "credit is
correct" case without the day-28 pair or the promo-eligibility rows;
seat boundaries tested only from the inside (missing 0 and 501); state
transitions collapsed into one end-to-end case; an exit criterion that
says "QA signs off when staging looks good"; an estimate that ignores
the window or an implicit cut.

## Repeatability notes

Fixed committed spec; anchors quote exact strings; the TC-table count,
seat-boundary, and requirement-reference checks are deterministic.
