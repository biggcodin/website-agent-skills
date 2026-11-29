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
