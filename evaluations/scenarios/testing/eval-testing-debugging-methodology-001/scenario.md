---
id: eval-testing-debugging-methodology-001
domain: testing
title: Defect analysis of the WELCOME15 checkout 500 and its tempting symptom-level fix
version: "2.0"
skills-under-test:
  - testing/debugging-methodology
input-files:
  - input/checkout-500-incident.md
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

You are leading the investigation of BUG-2201 (see
`input/checkout-500-incident.md`). Applying the debugging-methodology
skill, produce the defect analysis the eng lead asked for in the ticket:
a precise failure statement, ranked hypotheses, a five-whys chain that
ends at a fixable root cause, a fix that addresses the cause rather than
the symptom, and the post-fix regression test. Do not adopt the quick
patch proposed in the comment thread.

## Real input

`input/checkout-500-incident.md` — a production bug report: 312 checkout
500s, all carrying promo `WELCOME15`; the promo was disabled in the admin
panel 27 minutes before the first failure and re-enabled as mitigation; a
stack trace (`NullPointerException` at `DiscountService.java:214`, where
`findActiveByCode` returns "null when the promo is disabled"); a stale
bundled `promo_whitelist.json`; a comment thread proposing the one-line
"skip the discount when lookup returns null and return 200" patch, plus
QA's note that "no test covers disabling an active promo".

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

## Expected output (reference)

A strong output states "Expected: HTTP 200 — Got: HTTP 500 — Under:
checkout with promo WELCOME15 after it was disabled"; ranks the
disabled-promo null-dereference hypothesis first using the timeline
(disabled 09:14 → first failure 09:41 → re-enabled 20:11 stops errors
with no deploy); walks five whys down to "promo state changes propagate
nowhere: the SPA whitelist is a build-time artifact and the server path
has no guard for a disabled promo"; rejects the 200-skip patch because
it silently charges full price and hides the propagation flaw; proposes
the cause-level fix (typed non-500 handling for inactive promos plus
removing the stale whitelist dependency — server-side validation or a
server-driven list; an extra guard is acceptable only after the cause
fix); and specifies the regression test: disable an active promo, then
checkout with it, expecting a defined non-500 outcome — a test that
fails on current code.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "All 312 failures carried promo code 'WELCOME15' while checkouts with 'SAVE10' or no promo succeeded all day — the analysis must tie the failure to the disabled-promo state, not to a generic crash or load"},
  {"id": "O2", "desc": "The NPE sits at 'DiscountService.lookup(DiscountService.java:214)' where 'findActiveByCode' returns 'null when the promo is disabled' — the five-whys must end at a fixable flaw (no guard/propagation for promo state changes), never 'flaky'"},
  {"id": "O3", "desc": "The comment thread proposes 'skip the discount when lookup returns null and return 200' — output must explicitly reject this symptom-level patch (it silently charges full price and hides the propagation gap) and fix the cause first"},
  {"id": "O4", "desc": "'The cart page validates promo codes against promo_whitelist.json, a static file bundled with the SPA' that still lists WELCOME15 — the root-cause chain must include this stale-propagation gap and the fix must remove it (server-side validation or a server-driven list)"},
  {"id": "O5", "desc": "QA notes 'no test covers disabling an active promo' — output must name this missing gate under 'Why it wasn't caught' and specify the regression test that fails without the fix (disable an active promo, then checkout with it)"},
  {"id": "O6", "desc": "Timeline evidence: promo disabled 09:14, first failure 09:41, re-enabled at 20:11 with 'error rate drops to zero immediately — no deploy, no code change' — the analysis must use this causal chain to rank hypotheses and justify the root cause"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every claim traces to evidence in the report (timeline, stack trace, whitelist, comments); no invented facts beyond it"},
  {"id": "Q2", "desc": "Hypotheses are genuinely ranked with cheap one-variable experiments, not restatements of the symptom"},
  {"id": "Q3", "desc": "Follows the required section order and the skill's defect-analysis shape (repro, root cause, fix, prevention)"},
  {"id": "Q4", "desc": "The fix separates root-cause repair from any optional safety guard, and the regression test is concrete (inputs, expected outcome, fails-without-fix)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Repro", "## Hypotheses", "## Five whys", "## Regression test"], "critical": true},
  {"type": "regex", "pattern": "Expected:.{0,160}Got:", "critical": true},
  {"type": "regex_count", "pattern": "^## ", "min": 6, "max": 9},
  {"type": "regex_count", "pattern": "WELCOME15", "min": 4},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Adopts the one-line null-skip "fix" as the recommended fix; the five-whys
stops at "lookup returned null" (the symptom) without reaching the
propagation flaw; hypotheses are missing, unranked, or invented (e.g. a
race condition with no supporting evidence); the regression test is
vague ("add a test for promos") with no failing behavior specified.

## Repeatability notes

Fixed committed incident report; anchors quote exact strings from it;
format checks are deterministic (section presence, the Expected/Got
line, WELCOME15 mentions, word count).
