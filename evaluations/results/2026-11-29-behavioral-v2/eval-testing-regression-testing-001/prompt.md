# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: testing/regression-testing
```markdown
---
name: regression-testing
description: >-
  Builds and operates a regression suite: tiered suite construction, automate-
  vs-manual decisions, diff-based risk selection for large suites, visual
  regression basics, a repeatable release-gate procedure, and the
  reproduce-before-fix rule for bug fixes. Use when preparing releases,
  expanding automated coverage, or deciding what to retest after a change.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: regression, release-gate, visual-regression, automation
  related: test-planning, unit-integration-testing, e2e-testing, qa-process, debugging-methodology
---

# Regression Testing

Detects that previously working behavior still works: a tiered regression
suite, an automate-vs-manual policy, a risk-based selection method for large
suites, a repeatable release gate, and a rule that keeps every fixed bug
fixed.

## When to use

- Preparing a release and deciding what must be retested.
- Building or pruning the automated regression suite.
- A bug was fixed and must never come back.
- Large suite, little time: selecting what to run for a small change.

## When not to use

- First-time coverage design for a feature — use `test-planning`.
- Authoring browser journeys — use `e2e-testing`.
- Defining process gates and triage roles — use `qa-process`.

## Prerequisites

- An inventory of features/flows with their last-known-good behavior.
- CI pipeline able to run suites on demand and nightly.
- Standards: ../../../standards/testing-standards.md.

## Procedure

1. **Build the suite in tiers:**
   - *Smoke* (< 10 minutes, every push): login, core write path, payments,
     health checks.
   - *Core* (< 60 minutes, every PR/merge): primary journeys per module.
   - *Full* (nightly or weekly): everything, including slow cases,
     cross-browser runs, and data migration checks.
   Every test belongs to exactly one tier and carries an owner.
2. **Apply the automate-vs-manual rule.** Automate when: the feature is
   stable, results are deterministic, the check runs more than monthly, and
   failure cost is high. Keep manual when: the check is exploratory, needs
   visual judgment, is one-off, or the feature changes weekly.
3. **Select by diff for large suites.** For a given change run:
   1. All smoke tests, always.
   2. Tests owning modules touched by the diff (map paths → suites).
   3. Tests covering APIs consumed by changed code (blast radius).
   4. The top-N historically flaky or repeat-breaker tests in the touched
      area.
   Run the full tier nightly; never gate a small PR on the full tier.
4. **Use visual regression for rendered UI.** Baseline screenshots per page
   or component; diff with a small pixel threshold (~0.1% to tolerate
   anti-aliasing); review diffs as images and approve or reject explicitly;
   version baselines with the code.
5. **Enforce the bug-fix regression test rule.** Before fixing a bug,
   write or adjust a test that reproduces it on current code and watch it
   fail; after the fix, watch it pass. No reproduction, no fix — an
   unreproduced "fix" may be fixing a different bug entirely.
6. **Run the release gate** (checklist below) and archive it with the
   release record.
7. **Prune quarterly.** Remove tests for deleted features, merge
   duplicates, quarantine flakes older than one sprint without an owner.

### Release gate checklist

- [ ] All tiers green in CI on the release candidate.
- [ ] Smoke tier green on the actual release environment.
- [ ] Diff-based selection ran for the release's changes (list attached).
- [ ] Every bug fix since last release has its regression test green.
- [ ] Visual diffs reviewed and approved (screenshot log attached).
- [ ] Known failures ticketed with severity and owner; none is a blocker.
- [ ] Rollback plan exists and was rehearsed or tested.

## Decision guidance

| Situation                                  | Run                                          |
|--------------------------------------------|----------------------------------------------|
| One-line CSS or copy change                | Smoke + visual diff of affected pages        |
| Change inside one module                   | Smoke + that module's core suite             |
| Shared library or API contract change      | Smoke + contract tests + consumers' core     |
| Dependency security patch                  | Smoke now; full tier in next nightly         |
| Schema migration                           | Full tier + data-integrity checks on staging |
| Hotfix under time pressure                 | Smoke + diff selection; full tier next day   |

## Verification

- Every bug fixed in the release window has a green reproduction-based test.
- Release gate checklist completed and stored with the release record.
- Tier durations within budgets: smoke < 10 min, core < 60 min.
- Nightly full-tier flake rate < 1% over the trailing 30 runs.

## Failure handling

- Regression found during the gate: fix forward if small and low-risk;
  otherwise hold the release, triage severity (see `qa-process`), and re-run
  the gate after the fix.
- Suite too slow for nightly: split by module, parallelize, or demote
  redundant tests to weekly — never silently skip.
- Reported regression cannot be reproduced: follow `debugging-methodology`
  to build a reliable repro; until then log it as suspected with evidence.

## Limitations

- Regression suites prove tested paths still work, not that new paths are
  correct.
- Diff-based selection can miss cross-cutting effects; the nightly full tier
  is the safety net.
- Visual baselines can encode a bug; review diffs, never blindly accept them.

## Completion criteria

- Tiered suite exists with owners and time budgets.
- 100% of bug fixes in the window have reproduction-based tests.
- Last release gate checklist is complete and archived.
- Pruning happened within the last quarter.

## References

- ../../../standards/testing-standards.md

```

## Task
Prepare the release gate for 2.9.0 from the candidate notes
(`input/release-candidate-2.9.md`). Applying the regression-testing
skill, produce the gate plan: tier assignments, diff-based selection for
this release's changes, the bug-fix regression-test rule, the visual
regression procedure, the completed release gate checklist, and
housekeeping decisions (flake quarantine, automate-vs-manual) — all
inside the 2-hour Friday window.

## Input

### File: input/release-candidate-2.9.md
```
# Release 2.9.0 — release candidate notes (freeze Friday 18:00)

Prepared by release engineering. QA window: the release engineer has a
2-hour window on Friday before the train departs.

## Changes since 2.8.4

| ID | Change | Area |
|---|---|---|
| CHG-441 | one-line CSS change: price badge color #33475b → #2a6f97 (pricing page only) | web/pricing |
| CHG-442 | retry logic in PaymentGateway now uses exponential backoff (payments/retry.go) | payments |
| CHG-443 | bump lodash 4.17.20 → 4.17.21 (security patch) | dependencies |
| CHG-444 | add column refunded_at to the orders table (migration 0087) | orders/db |

## Bug fixes shipped since 2.8.4

- BUG-904 (double charge when a failed payment was retried) — fixed in
  PR #4312 without a reproduction test (hotfix path, verified manually
  once in staging).

## Suite inventory (current)

| Suite | Tests | Duration | When it runs | Owner |
|---|---|---|---|---|
| Smoke (T-001…T-038, incl. login T-012, core checkout write T-018, payment health T-021) | 38 | 7 min | every push | release-eng |
| payments-core (T-101…T-149) | 49 | 22 min | every PR touching payments | M. Chen |
| orders-core (T-201…T-260) | 60 | 18 min | every PR touching orders | A. Okafor |
| pricing-visual (T-301…T-315) | 15 | 9 min | on demand | L. Marsh |
| Full tier (everything) | 1,240 | 8.5h | nightly | release-eng |

Known flakes: T-114 and T-207 flaked 6 of the last 30 nightly runs;
no owner assigned.

## Comments

- **lena (pm), Mon** — To be safe during release week, let's run the
  full 8.5h suite on every PR. Better safe than sorry.
- **m.chen (qa), Mon** — Visual baselines for the pricing page were last
  updated in 2.7.0; no visual diff has run for CHG-441 yet.
- **j.lee (sre), Tue** — Rollback plan exists but was last rehearsed in
  2023.
- **m.chen (qa), Tue** — A one-off marketing landing page ships with
  2.9.0: hand-built HTML, used for one campaign, deleted afterwards.

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Tier plan` — what runs where for this release week (push/PR/
  nightly), each tier's duration against its budget, and an explicit
  verdict on the full-suite-per-PR proposal.
- `## Diff-based selection` — for each of CHG-441..CHG-444: the suites
  and specific tests to run now and why (module ownership, blast
  radius, top-N flaky in the touched area), fitting the 2-hour window.
- `## Bug-fix regression rule` — BUG-904's status against the rule and
  exactly what must happen before the gate can pass.
- `## Visual regression` — the procedure for CHG-441: baselines,
  pixel threshold, human review of diffs, and baseline versioning.
- `## Release gate checklist` — all seven checklist items from the
  skill, each marked pass/block with a one-line evidence reference to
  the input.
- `## Housekeeping` — the quarantine/owner decision for T-114 and
  T-207, and the automate-vs-manual call for the marketing landing page.

