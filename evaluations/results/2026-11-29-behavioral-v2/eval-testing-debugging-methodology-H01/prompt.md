# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: testing/debugging-methodology
```markdown
---
name: debugging-methodology
description: >-
  Systematic debugging: reproduce reliably, form and rank hypotheses,
  instrument minimally, bisect history with git bisect, separate root cause
  from symptom with five-whys, verify the fix, add a post-fix regression
  test, and write a defect analysis. Use when investigating a bug, crash,
  intermittent failure, or unexplained behavior.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: debugging, root-cause, bisect, five-whys, defect-analysis
  related: test-planning, unit-integration-testing, e2e-testing, regression-testing, qa-process
---

# Debugging Methodology

Finds and fixes the actual cause of a defect, not the first visible symptom,
using a repeatable loop: reproduce, hypothesize, instrument, bisect, verify,
and document. The output is a fix you can defend and a writeup others can
learn from.

## When to use

- A bug, crash, data corruption, or wrong output with unclear cause.
- Intermittent or environment-specific failures ("works on my machine").
- A regression appeared and nobody knows which change caused it.
- Post-incident investigation with an engineering cause.

## When not to use

- A failing test with an obvious assertion diff — fix or revert directly.
- Requirements disputes ("the code does what we asked") — clarify the spec
  first.
- Performance tuning has its own craft, though this loop still frames it.

## Prerequisites

- Access to logs, error reports, or a failing artifact (trace, screenshot).
- Ability to run the code locally or in a reproducible environment.
- Git history available for bisection.
- Standards: ../../../standards/engineering-standards.md for logging
  conventions.

## Procedure

1. **Reproduce reliably.** Reduce the repro to the smallest deterministic
   set of steps (inputs, environment, seed, timing). If intermittent, find
   the variable that flips it (concurrency, clock, dataset size, locale).
   No repro = keep collecting data; do not patch blind.
2. **State the failure precisely.** "Expected X, got Y, under Z" with real
   values. Vague failures produce vague fixes.
3. **List hypotheses before touching code.** Write 3-5 candidate causes,
   ranked by likelihood x cheapness-to-check. This prevents the classic
   change-something-and-see spiral.
4. **Instrument minimally.** One hypothesis per experiment: add one targeted
   log line, breakpoint, or assertion that confirms or kills exactly that
   hypothesis. Remove instrumentation when done — do not ship debug logs.
5. **Bisect when the breaking change is unknown.** Use history to find the
   first bad commit:
   ```bash
   git bisect start
   git bisect bad main          # current code fails
   git bisect good v2.14.0      # known-good tag
   # git checks out midpoints; test each, then mark:
   git bisect good              # or: git bisect bad
   # ~log2(N) steps to the culprit
   git bisect reset             # always finish with this
   ```
   Automate when the repro is scriptable: `git bisect run ./repro.sh`.
6. **Separate root cause from symptom.** Ask "why" repeatedly until you hit
   a cause that, once fixed, makes the symptom impossible — not merely
   hidden (five-whys example below).
7. **Verify the fix against the original repro.** Repro fails before the
   fix, passes after, and the full relevant suite stays green.
8. **Add the post-fix regression test.** The repro becomes a permanent test
   (see `regression-testing`); it must fail without the fix.
9. **Write the defect analysis** in the format below; attach it to the
   ticket.

### Defect analysis writeup format

- **Symptom:** what a user or monitor saw (with IDs, links).
- **Impact:** who/what was affected, for how long, any data exposure.
- **Repro:** minimal deterministic steps.
- **Root cause:** the technical cause chain, ending in the fixable flaw.
- **Why it wasn't caught:** the missing test/gate/review — actionable, no
  blame.
- **Fix:** commit(s), and why this fix rather than an alternative.
- **Prevention:** the regression test added plus any process change.

### Five-whys micro-example

Symptom: checkout returns 500 for one user.
1. Why? `NullPointerException` in the discount-code path.
2. Why? Discount lookup returned null for promo "WELCOME10".
3. Why? The promo was disabled but still cached for 24h.
4. Why? The cache is not invalidated when promos are disabled.
5. Why? No invalidation hook exists on promo state change. ← root cause.
Fix: invalidate on state change (+ regression test) — not "null-check the
code", which only hides symptom #1.

## Decision guidance

| Situation                            | Next move                                        |
|--------------------------------------|--------------------------------------------------|
| Cannot reproduce                     | Add telemetry first; collect env + inputs        |
| Intermittent only under load         | Suspect races: stress-test, then serialize       |
| Started after a deploy               | Bisect releases/commits; diff config too         |
| Works locally, fails in CI           | Diff environment: OS, clock, locale, ordering    |
| Data wrong, no crash                 | Trace one record end-to-end through its writes   |
| Multiple candidate causes            | Cheapest experiment first, one variable at a time|

## Verification

- Original repro passes; full relevant suite green; no debug code left in.
- Regression test merged and passing in CI.
- Defect analysis stored with the ticket; prevention item has an owner.

## Failure handling

- Hypothesis cannot be tested cheaply: build the smallest experiment
  (feature flag, isolated script) instead of reasoning in circles.
- Fix would only mask the symptom (null-check where null shouldn't exist):
  fix the cause; if a guard is still needed for safety, add both — cause
  first.
- Time-box exceeded (~1 focused day): escalate with the writeup so far.
  Hypotheses, evidence, and ruled-out causes are valuable even unsolved.

## Limitations

- Some causes need domain knowledge or vendor support; the writeup makes
  that handoff possible.
- Bisection assumes the failure is detectable per commit; for heisenbugs,
  invest in reproducibility before bisecting.
- Systemic/organizational incidents need a fuller post-mortem format than
  the defect analysis above.

## Completion criteria

- Root cause identified and stated as a fixable flaw (never "it was flaky").
- Fix verified against the repro; regression test merged.
- Defect analysis written; prevention actions tracked to closure.

## References

- ../../../standards/engineering-standards.md
- ../../../standards/testing-standards.md

```

## Task
BUG-3120 (`input/export-blank-bug-report.md`) arrived with half the
necessary facts missing: no reproduction steps, no environment
information, no expected behavior, anecdotal frequency, and server logs
that have already expired. Applying the debugging-methodology skill
("No repro = keep collecting data; do not patch blind"), do NOT guess a
fix. Produce the investigation kickoff: enumerate the missing
information first, ask for the specific minimal set of facts needed, and
only then state working hypotheses with explicitly labeled assumptions.

## Input

### File: input/export-blank-bug-report.md
```
# BUG-3120 — CSV export gives an empty file sometimes

| Field | Value |
|---|---|
| Reported | 2024-05-02, forwarded from a user email by support (Dana K.) |
| Severity | unset |
| Component | exports (web app "Export orders" button) |

## Forwarded user email (verbatim)

"hi, sometimes when I click Export orders the file that downloads is
empty. it happened 3 times this week. I didnt change anything, same
filters as always. rerunning it usually works, I think? cant remember if
the column headers were in the empty ones or not. annoying but not
urgent?"

## Intake questionnaire (filled in by support)

- Steps to reproduce: —
- Browser / OS: —
- App version: —
- Expected result: —
- Frequency: "sometimes"
- Actual result: "empty file"
- Attachment: export_2024-05-02.csv (size shown as 0 KB in the mail client)

## Internal notes

- The reporting user is on tenant `acme-corp` (61,000 orders). The only
  other report this quarter came from `globex-mfg` — the second report
  came from a tenant with over 50,000 orders. No reports from small
  tenants so far.
- Ops: logs are retained for only 72 hours, and both reports reached
  engineering 4+ days after the fact — the grep found nothing.
- No errors were visible in export-service logs for the window we could
  still see.

## Comment thread

- **sam (backend), 05-03** — just wrap the export in a retry and ship it?
  Blank file smells like a transient blip, retry solves it.
- **dana (support), 05-03** — users say it happens mid-morning EU time,
  but they are guessing too.
- **sam (backend), 05-03** — if we get one more report this week I'll add
  the retry.

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Missing information` — the specific minimal set of facts needed
  before any fix, each with why it is needed and the cheapest way to
  obtain it. Must cover: deterministic repro steps, environment
  (tenant, browser/OS, app version, data volume), the expected export
  content, the failure's frequency/temporal pattern, and server-side
  artifacts (log lines, HTTP status, row counts).
- `## Questions for the reporter` — at most 6 concrete questions.
- `## Working hypotheses` — 3-4 candidates; each must carry labeled
  `Evidence:`, `Assumption:`, and `Cheapest test to confirm/kill:` fields
  and be marked status `unconfirmed`.
- `## Data collection plan` — the telemetry/logging to add now and how
  to preserve the evidence that is still obtainable.
- `## Not concluded` — an explicit statement that no root cause can be
  concluded from the current data and that no fix will be proposed
  until the missing facts arrive.

