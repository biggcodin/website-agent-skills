---
name: test-planning
description: >-
  Produces a test strategy and test plan from requirements: scope and risk
  assessment, test-level allocation, entry/exit criteria, test case design
  with equivalence partitioning, boundary values, and decision tables,
  traceability to requirements, and effort estimation. Use when planning
  testing for a feature, release, or project, or when asked for a test plan
  or QA scope.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: test-strategy, test-plan, risk-assessment, traceability, estimation
  related: unit-integration-testing, e2e-testing, regression-testing, qa-process, debugging-methodology
---

# Test Planning

Turns requirements into a concrete, risk-based test plan: what to test, at
which level, with which techniques, how much effort it takes, and what
"done" means. The output is a test strategy document a team can execute and
a reviewer can audit — not a wish list.

## When to use

- Planning test coverage for a new feature, epic, or release.
- Asked for "a test plan", "test strategy", or "QA scope" for work that is
  about to start.
- Deciding how to split effort between unit, integration, E2E, and manual
  testing.
- Reviewing whether an existing plan actually covers the risky parts of a
  change.

## When not to use

- Writing the tests themselves — use `unit-integration-testing` or
  `e2e-testing`.
- Setting up the QA workflow, gates, or triage — use `qa-process`.
- Investigating a specific failure — use `debugging-methodology`.

## Prerequisites

- Requirements or acceptance criteria exist (tickets, spec, user stories).
- An architecture overview and the list of integrations in scope.
- Release cadence and available test environments are known.
- Standards: read ../../../standards/testing-standards.md for suite layout,
  naming, and coverage conventions used in this repository.

## Procedure

1. **Define scope.** List features in scope, items explicitly out of scope,
   and the reason each exclusion is acceptable. A plan without exclusions
   will balloon silently.
2. **Assess risk per item.** Score each feature on impact (1 = cosmetic,
   2 = degraded experience, 3 = money/legal/data loss) and likelihood of
   defect (1 = simple/unchanged, 2 = moderate, 3 = complex or new code).
   Risk = impact x likelihood; items scoring >= 4 get detailed test design.
3. **Allocate test levels.** Assign each risk area to levels:
   - Level 1 unit: business logic, validation, edge cases (fast, in-PR).
   - Level 2 integration: service boundaries, DB queries, contracts.
   - Level 3 E2E: critical user journeys only (see `e2e-testing`).
   - Level 4 manual/exploratory: usability, visual, ambiguous new flows.
   - For each level, name the seam tests go through — the public interface
     or the highest existing seam, never internals; if a test must reach
     past the interface, the module shape is wrong [seam discipline
     re-expressed from mattpocock/skills to-spec and tdd, MIT]. Confirm
     the seam choice with the feature owner.
4. **Set entry and exit criteria.** Entry: slice is code-complete, tests
   reviewed, environment available. Exit: all planned cases run, zero open
   blocker/major defects, coverage threshold met on changed code, known
   risks documented. Criteria must be objectively checkable.
5. **Design test cases per requirement** using these techniques:
   - *Equivalence partitioning*: group inputs expected to behave the same;
     pick one value per partition.
   - *Boundary value analysis*: test each partition edge plus one value
     inside and one outside.
   - *Decision tables*: for rules combining 2-4 conditions, enumerate the
     condition combinations and the expected action for each.
6. **Build the traceability matrix.** One row per requirement: requirement
   ID, test case IDs per level, status. Every requirement needs at least
   one test; every test needs a requirement it serves.
7. **Estimate.** Rough ratios: unit tests ~0.3-0.5x the coding estimate of
   the slice; integration ~0.5x; each E2E journey 0.5-2 days including data
   setup and a flake budget; exploratory 1-2 sessions per epic.
8. **Review and sign off.** Walk the plan with the feature owner and QA;
   record accepted risks and exclusions inside the plan document itself.

### Worked example: boundary values

Function contract: `set_discount(percent)` accepts an integer 1..100.

| Partition        | Sample values | Expected result       |
|------------------|---------------|-----------------------|
| Below range      | 0, -1         | rejected              |
| Lower boundary   | 1             | accepted              |
| Valid middle     | 50            | accepted              |
| Upper boundary   | 100           | accepted              |
| Above range      | 101           | rejected              |
| Wrong type       | "50", 50.5    | rejected (typed error)|

## Decision guidance

| Situation                            | Technique / action                          |
|--------------------------------------|---------------------------------------------|
| Numeric or range input               | Equivalence partitioning + boundary values  |
| Business rule combining conditions   | Decision table                              |
| Stateful workflow (order lifecycle)  | State-transition cases for every transition |
| Many similar screens/locales         | Pairwise sampling instead of full cross     |
| Timing, retry, concurrency behavior  | Fault-injection test at integration level   |
| Risk score 1-2                       | One happy-path case; rely on unit suite     |

## Verification

- Traceability matrix complete: every in-scope requirement maps to >= 1
  test case, and every listed case maps to a requirement.
- Every risk item scoring >= 4 has designed cases at >= 2 levels.
- Exit criteria are numeric or binary — no "works well" adjectives.
- Estimate total fits the release window; if not, the cut is recorded in
  the plan, never left implicit.

## Failure handling

- Requirements unclear: block with specific questions to the feature owner;
  mark the plan "draft pending clarification" — do not guess scope.
- Estimate exceeds capacity: reduce breadth bottom-up (cut E2E first, keep
  unit depth), renegotiate scope, and record the accepted risk.
- New requirement lands mid-cycle: add matrix rows, re-score risk, and
  re-baseline exit criteria with an explicit note in the plan.

## Limitations

- Risk scores are judgment; calibrate them against defects that escape.
- A plan cannot cover unknown unknowns — exploratory charters (see
  `qa-process`) cover the space the plan does not list.
- Traceability matrices rot; review them at release planning, not per commit.

## Completion criteria

- Strategy document contains: scope, risk table, level allocation, entry
  and exit criteria, designed test cases, traceability matrix, estimate,
  and accepted risks.
- A reviewer other than the author has signed off.
- The plan cites the requirements source it was built from.

## References

- ../../../standards/testing-standards.md
