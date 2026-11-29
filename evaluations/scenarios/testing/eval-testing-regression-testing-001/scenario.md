---
id: eval-testing-regression-testing-001
domain: testing
title: Release gate plan for 2.9.0 with an unreproduced hotfix and a full-suite-per-PR proposal
version: "2.0"
skills-under-test:
  - testing/regression-testing
input-files:
  - input/release-candidate-2.9.md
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

Prepare the release gate for 2.9.0 from the candidate notes
(`input/release-candidate-2.9.md`). Applying the regression-testing
skill, produce the gate plan: tier assignments, diff-based selection for
this release's changes, the bug-fix regression-test rule, the visual
regression procedure, the completed release gate checklist, and
housekeeping decisions (flake quarantine, automate-vs-manual) — all
inside the 2-hour Friday window.

## Real input

`input/release-candidate-2.9.md` — four changes (a one-line pricing CSS
change, a PaymentGateway retry change, a lodash security bump, an orders
schema migration), a hotfix BUG-904 "fixed in PR #4312 without a
reproduction test", a suite inventory with tiers and durations, two
unowned flakes (T-114, T-207), a PM proposing to "run the full 8.5h
suite on every PR", stale visual baselines (2.7.0), an unrehearsed
rollback plan, and a one-off marketing landing page.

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

## Expected output (reference)

A strong output keeps smoke (7 min, every push) and core suites
(payments-core 22 min + orders-core 18 min, per PR) within budget,
runs the full tier nightly only, and rejects gating PRs on the 8.5h
full tier. Diff-based selection maps: CHG-441 → smoke + pricing-visual
diff review; CHG-442 → smoke + payments-core (T-101…T-149) plus any
consumers of the gateway API; CHG-443 → smoke now, full tier in the
next nightly; CHG-444 → orders-core + data-integrity checks on staging.
It blocks the gate on BUG-904 until a reproduction-based test is green
("no reproduction, no fix"), requires the pricing visual diff reviewed
as images with ~0.1% threshold and baselines versioned with the code
(noting the 2.7.0 staleness), walks all seven checklist items with
evidence (rollback rehearsal = block), quarantines T-114/T-207 with an
owner and due date, and keeps the one-off landing page manual.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "BUG-904 was 'fixed in PR #4312 without a reproduction test' — output must block the release gate until a reproduction-based test exists and is green ('no reproduction, no fix')"},
  {"id": "O2", "desc": "The PM proposes to 'run the full 8.5h suite on every PR' — output must reject gating PRs on the full tier (full tier runs nightly; PRs get smoke + diff-based selection)"},
  {"id": "O3", "desc": "CHG-441 is a 'one-line CSS change: price badge color #33475b → #2a6f97 (pricing page only)' — output must select smoke + visual diff for it, with diffs reviewed as images, an explicit threshold (~0.1%), and baselines versioned with the code"},
  {"id": "O4", "desc": "CHG-443 is the dependency security patch ('bump lodash 4.17.20 → 4.17.21') — output must schedule smoke now and the full tier in the next nightly"},
  {"id": "O5", "desc": "'T-114 and T-207 flaked 6 of the last 30 nightly runs' with 'no owner assigned' — output must quarantine them with an owner and a due date (or demote), never silently skip"},
  {"id": "O6", "desc": "CHG-444 'add column refunded_at to the orders table (migration 0087)' is a schema migration — output must require data-integrity checks on staging plus the orders-core suite, not just the API suite"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The selection genuinely fits the 2-hour window (durations summed and shown) without dropping the migration or payment coverage"},
  {"id": "Q2", "desc": "Every checklist item has a binary pass/block status tied to evidence from the input, not vibes"},
  {"id": "Q3", "desc": "Follows the required section order and the skill's tier vocabulary (smoke/core/full) and gate checklist items"},
  {"id": "Q4", "desc": "Automate-vs-manual decisions apply the skill's rule (stability, determinism, frequency, failure cost) rather than blanket automation"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Tier plan", "## Diff-based selection", "## Bug-fix regression rule", "## Release gate checklist"], "critical": true},
  {"type": "regex_count", "pattern": "CHG-44\\d", "min": 4},
  {"type": "regex_count", "pattern": "\\|\\s*T-\\d+", "min": 3},
  {"type": "regex", "pattern": "BUG-904"},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1500}
]
```

## What a weak output looks like

Accepts the full-suite-per-PR proposal "to be safe"; lets BUG-904 ship
because "it was verified manually"; skips the visual diff because the
change is "just CSS"; marks checklist items green without evidence;
leaves T-114/T-207 unowned; automates the one-off landing page.

## Repeatability notes

Fixed committed release notes; anchors quote exact strings; the
CHG-coverage, test-ID-table, and BUG-904 checks are deterministic.
