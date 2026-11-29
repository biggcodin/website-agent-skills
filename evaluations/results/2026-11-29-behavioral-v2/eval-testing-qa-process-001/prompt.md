# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: testing/qa-process
```markdown
---
name: qa-process
description: >-
  Designs and tunes the QA process itself: definition-of-done gates, test
  environment management, release checklists, defect triage with a
  severity/priority matrix, metrics that matter (escape rate, flake rate),
  automation pyramid governance, and exploratory testing charters. Use when
  setting up QA workflows, release gates, or improving defect handling.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: qa, triage, release-checklist, metrics, exploratory-testing
  related: test-planning, regression-testing, e2e-testing, unit-integration-testing, debugging-methodology
---

# QA Process Design

Designs the quality system around the product: gates that are cheap to pass,
environments that do not lie, triage that is fast and fair, and metrics that
predict escapes instead of decorating dashboards.

## When to use

- Setting up or overhauling QA for a team or product.
- Releases feel risky, defects escape to production, or triage is chaotic.
- Asked for a definition of done, release checklist, or QA metrics.

## When not to use

- Writing a specific test plan for a feature — use `test-planning`.
- Authoring tests — use `unit-integration-testing` / `e2e-testing`.
- Investigating one bug — use `debugging-methodology`.

## Prerequisites

- Release cadence known (continuous, weekly, or dated).
- Test environments and their owners identified.
- Standards: ../../../standards/testing-standards.md and
  ../../../standards/engineering-standards.md.

## Procedure

1. **Define definition-of-done gates.** Keep the list short and enforceable:
   - [ ] Unit + integration tests written and green on the PR.
   - [ ] Critical journeys covered; E2E smoke green.
   - [ ] Code review approved (see `code-review`).
   - [ ] No new blocker/major defects open.
   - [ ] Docs, flags, or migration notes updated when the change needs them.
2. **Manage test environments deliberately.** Record for each: purpose,
   owner, data policy, refresh cadence (table below). Environment drift is
   the top cause of "passed in staging, broke in production".
3. **Adopt the release checklist.** Store it with the release record; the
   full gate lives in `regression-testing`.
4. **Run defect triage with a severity/priority matrix.** Severity =
   technical impact (set by QA/engineering); priority = fix order (set by
   product with severity as input). New defects get both within one
   business day.
5. **Track metrics that predict escapes:**
   - *Escaped defect rate* = production-found defects / total defects found,
     per release. Target trend: < 10% and falling.
   - *Flake rate* = flaky runs / total runs, per suite. Budget: < 1% for
     smoke and < 2% overall; above that, fixing flakes outranks new tests.
   - *Mean time to triage*: report → severity assigned. Target < 1 day.
   Do NOT track raw test counts or "cases executed" — they reward volume.
6. **Govern the automation pyramid.** Target shape ~70% unit / ~20%
   integration / ~10% E2E. Review quarterly: if E2E share grows past ~15%,
   push coverage down a level; if unit share shrinks, budget refactor time.
7. **Run exploratory testing with charters.** A charter is a 60-90 minute
   time-boxed session: "Explore <area> with <resource/technique> to
   discover <risk>". Log findings as tickets; note coverage of the charter
   area at the end.

### Environment table

| Environment | Purpose             | Data policy               | Refresh    |
|-------------|---------------------|---------------------------|------------|
| Local/CI    | Fast feedback       | Synthetic, seeded         | Every run  |
| Staging     | Release gate        | Anonymized prod-like      | Weekly     |
| Pre-prod    | Migrations, perf    | Prod-shaped volume        | Per release|
| Production  | Truth + monitors    | Real; synthetics read-only| Continuous |

### Severity x priority matrix

| Severity \ Priority | P1 (now)              | P2 (this release)     | P3 (backlog)           |
|---------------------|-----------------------|-----------------------|------------------------|
| S1 blocker          | Hotfix, drop other work | —                   | —                      |
| S2 major            | Fix in current sprint | Top of next release   | Accept + document      |
| S3 minor            | Batched               | Reviewed monthly      | On demand              |
| S4 cosmetic         | Batched               | Opportunistic         | Close if stale         |

## Decision guidance

| Question                                 | Guidance                                      |
|------------------------------------------|-----------------------------------------------|
| Gate fails too often, devs bypass it     | Shrink gate to smoke + PR tests (< 15 min)    |
| Too many S2 defects at release           | Pyramid review + better test planning         |
| Triage disputes                          | Severity is impact-based; document examples   |
| Exploratory findings repeat              | Promote each to an automated regression test  |
| Metrics ignored                          | Replace volume metrics with escape/flake      |

## Verification

- DoD gates checked per PR, not discovered at release time.
- Every defect has severity and priority within one business day
  (sample 10 tickets).
- Escape rate and flake rate computed for the last 3 releases and trending.
- At least one exploratory charter per epic, with findings ticketed.

## Failure handling

- Environments drifting: assign a named owner and a weekly refresh job;
  block releases on drift-prone differences.
- Gate routinely bypassed: shorten gate runtime first — a gate slower than
  ~15 minutes gets bypassed under pressure.
- Triage paralysis: apply the matrix defaults; product may override
  priority only, never severity.

## Limitations

- Process cannot compensate for missing test infrastructure or flaky suites.
- Metrics are trailing indicators; read trends, not single numbers.
- Small teams may merge triage and release roles — keep the matrix anyway.

## Completion criteria

- DoD, release checklist, and matrix published and referenced in workflow
  documentation.
- Dashboard shows escape rate, flake rate, and time-to-triage.
- Environment table current, with named owners.
- Last two releases passed through the gate with archived checklists.

## References

- ../../../standards/testing-standards.md
- ../../../standards/engineering-standards.md

```

## Task
ShopFast's QA process is bypassed and unmeasured (see
`input/qa-audit.md`). Applying the qa-process skill, produce a redesign
that fixes the definition-of-done gates, introduces a severity/priority
triage matrix for the sample backlog, replaces the volume metrics with
metrics that predict escapes, repairs the environment table, corrects
the automation pyramid, and introduces exploratory charters.

## Input

### File: input/qa-audit.md
```
# QA process audit — ShopFast (May 2024)

Scope: whole product. Release cadence: weekly (Thursday 18:00 train).
Prepared after two "passed in staging, broke in production" incidents in
April.

## Current definition of done (9 gates, checked per PR)

1. Unit tests written for the whole release
2. All integration tests green
3. Full regression suite green (~3h)
4. Manual pass of all epics (~1h)
5. Code review approved
6. Product sign-off
7. No new blocker defects
8. Performance spot-check
9. Docs updated

Reality: 14 of 20 PRs merged with gates unchecked last month. Developers
report the gate consumes most of an afternoon and "someone always merges
anyway".

## Environments

| Environment | Owner | Data policy | Refresh |
|---|---|---|---|
| Local/CI | platform team | synthetic | every run |
| Staging | none | refreshed by hand from a production dump, including real customer emails | refreshed when someone remembers |
| Pre-prod | does not exist | — | — |

Staging drift is the suspected contributor in both April incidents.

## Defect backlog (sample for triage review)

| Ticket | Description | Label |
|---|---|---|
| BUG-1183 | Customer deleted a project via two concurrent browser sessions; data unrecoverable | medium |
| BUG-1207 | Footer typo "Refound policy" | medium |
| BUG-1211 | Checkout crashes for Safari 16 users on the payment step | high |
| BUG-1215 | GET /api/cart returns 500 for an empty cart | high |

Labels are chosen by whoever reports the ticket; nobody separates
technical impact from fix order. Median time from report to a label:
6 days.

## Metrics dashboard (what leadership sees)

- test cases executed: 4,812 this sprint
- tests written per sprint: 156
- defects found last release: 87 total, 22 of them in production
- smoke suite: 9 flaky failures across 300 runs last month

## Automation inventory

1,240 automated tests: 310 unit, 372 integration, 558 E2E.
The E2E suite runs 74 minutes and is the largest maintenance cost and
the top source of CI flake.

## Exploratory testing

No exploratory sessions; testers click around before a release.

## Team notes

- Staffing: 2 QA engineers, 11 developers.
- Leadership asks for "a number that tells us if quality is improving".

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## DoD gates` — at most 5 gates, each objectively checkable, sized so
  the whole gate can run in under 15 minutes on a PR.
- `## Triage matrix` — a table `Ticket | Severity | Priority | Action`
  for the four sample bugs, plus one line stating who sets severity and
  who sets priority and the SLA for new defects.
- `## Metrics` — the escaped-defect rate, flake rate, and mean time to
  triage computed from the audit numbers, each against its target, and
  an explicit decision to retire the two volume metrics.
- `## Environments` — a table with purpose, owner, data policy, and
  refresh cadence per environment; staging must get an owner, a weekly
  refresh, and an anonymized data policy.
- `## Pyramid` — current vs target suite shares with the two corrective
  actions the skill prescribes.
- `## Exploratory charter` — one charter in the
  "Explore <area> with <resource> to discover <risk>" format, with the
  timebox.

