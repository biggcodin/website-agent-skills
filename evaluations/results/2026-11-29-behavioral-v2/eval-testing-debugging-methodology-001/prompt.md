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
You are leading the investigation of BUG-2201 (see
`input/checkout-500-incident.md`). Applying the debugging-methodology
skill, produce the defect analysis the eng lead asked for in the ticket:
a precise failure statement, ranked hypotheses, a five-whys chain that
ends at a fixable root cause, a fix that addresses the cause rather than
the symptom, and the post-fix regression test. Do not adopt the quick
patch proposed in the comment thread.

## Input

### File: input/checkout-500-incident.md
```
# BUG-2201 — POST /checkout returns 500 for checkouts using promo WELCOME15

| Field | Value |
|---|---|
| Reported | 2024-05-13 20:40 UTC (PagerDuty alert `checkout-5xx-rate`) |
| Severity | S2 — checkout broken for a subset of users |
| Component | checkout-api 2.21.0 (deployed 2024-05-06) |
| Environment | production, all regions |

## Symptom

`POST /checkout` returns HTTP 500 with body `{"error": "internal_error"}`.

- 312 failed checkout requests between 2024-05-13 09:41 and 20:11 UTC —
  0.4% of all checkout attempts in that window (78,900 attempts).
- Every failed request carried promo code `WELCOME15`.
- Checkouts with promo `SAVE10`, other codes, or no code succeeded all day.

## Timeline (all 2024-05-13, UTC)

| Time | Event |
|---|---|
| 09:14 | Marketing disables promo `WELCOME15` in the admin panel (`promos.active = FALSE`) |
| 09:41 | First checkout 500 using `WELCOME15` |
| 20:11 | Mitigation: `WELCOME15` re-enabled; error rate drops to zero immediately — no deploy, no code change |

## Stack trace (representative)

```
2024-05-13 09:41:22.411 UTC checkout-api[7741] ERROR — 500 on POST /checkout corr_id=9f2c-8a11
java.lang.NullPointerException: promo 'WELCOME15' resolved to null
    at com.shop.pay.DiscountService.lookup(DiscountService.java:214)
    at com.shop.pay.CheckoutController.applyDiscount(CheckoutController.java:88)
```

## Code

`DiscountService.java` lines 206-216:

```java
// loads the promo row; the query filters on active = TRUE
PromoRow lookupRow = promoRepo.findActiveByCode(code);  // null when the promo is disabled
return lookupRow.getPercent();                          // line 214 — NPE site
```

`CheckoutController.java` line 88 calls `discountService.lookup(code)`
and uses the result as the discount percent for the order.

## Cart-entry validation

The cart page validates promo codes against `promo_whitelist.json`, a
static file bundled with the SPA at build time. The file still lists
`WELCOME15`. Server-side changes to the `promos` table do not propagate
to this file; it is regenerated only on a frontend release.

## Impact

Mean cart value of the failed attempts: $132. Estimated abandoned cart
value: ~$41,000. Support tickets opened in the window: 47.

## Comment thread

- **dario (payments), 21:02** — Cheapest fix: in applyDiscount, skip the
  discount when lookup returns null and return 200. One-line change,
  ships tomorrow.
- **priya (QA), 21:15** — no test covers disabling an active promo; the
  promo suite only covers applying valid codes.
- **lee (eng lead), 21:30** — Before anyone codes: write this up
  properly. Root cause, not the quick patch. I want the five-whys and
  the regression test in the ticket.

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Repro` — the failure stated precisely as one line of the form
  `Expected: <X> — Got: <Y> — Under: <Z>` using real values from the
  report, followed by minimal deterministic steps to reproduce.
- `## Hypotheses` — 3-5 candidate causes ranked by likelihood ×
  cheapness-to-check; each with the single-variable experiment that would
  confirm or kill it.
- `## Five whys` — a numbered chain from the 500 down to a fixable root
  cause.
- `## Fix` — the cause-level fix and why it beats the alternatives,
  explicitly rejecting the proposed "skip the discount ... return 200"
  patch.
- `## Regression test` — the permanent test added with the fix,
  specified concretely enough to implement and stated so it fails on
  current code.
- `## Why it wasn't caught` — the missing test/gate/review, stated
  without blame.

