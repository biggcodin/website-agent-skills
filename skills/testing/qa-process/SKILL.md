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
