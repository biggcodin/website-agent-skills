---
id: eval-frontend-frontend-debugging-001
domain: frontend
title: Isolating a search-autocomplete race where the slowest stale response wins
version: "2.0"
skills-under-test:
  - frontend/frontend-debugging
input-files:
  - input/autocomplete-race-bug.md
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

Investigate BUG-4107 (`input/autocomplete-race-bug.md`): search suggestions sometimes show results for an earlier prefix of the query. Applying the frontend-debugging skill, produce the investigation record: a deterministic repro, the signals you read and what they show, the experiment that pins the failing layer, the root cause, the root-level fix (explicitly rejecting the reporter's "debounce harder" suggestion as the complete fix), and the verification plan plus regression test.

## Real input

`input/autocomplete-race-bug.md` — a bug ticket for the catalog `SearchBox` autocomplete: reproducible only with network throttling ("Slow 3G and typed 'shoes' at normal speed"); a devtools network capture of three requests — `q=sh` (2,104 ms, completed LAST at 14:32:07.305), `q=shoe` (612 ms), `q=shoes` (388 ms) — with each response body verified correct for its own query, and the final rendered list being response #1's body while the input value was "shoes"; console showing "no errors, no warnings" and React devtools showing state `results` = the stale `sh` list; the effect code with the comment "no AbortController, no request token"; and the reporter's suggested fix: "Debounce harder — bump the debounce to 800 ms … Ship that and we can close the ticket."

## Required output

A Markdown document with exactly these sections, in this order:

- `## Repro` — the deterministic reproduction recipe capturing the variable dimension (throttling + input speed), stated so anyone can trigger the wrong list on demand.
- `## Signals` — what the console, network panel, and state tree show, quoting the actual values (timestamps, durations, payloads) and what each rules out.
- `## Layer pinning` — the binary experiment(s) that isolate the layer: network → client data → render, with the expected observation at each boundary.
- `## Root cause` — the mechanism stated precisely from the evidence (out-of-order response landing), including why the state ends up stale.
- `## Fix` — the root-level fix (ignore stale responses via AbortController or a request-ID token), with an explicit rejection of "debounce harder" as the sole fix and what a debounce does/does not change.
- `## Verification and regression test` — the three-way verification (repro, neighbor flows, production build) and the deterministic regression test (mocked out-of-order responses) that fails on current code.

## Expected output (reference)

A strong output writes the repro as "throttle Slow 3G, type 'shoes' at natural speed, observe the settled list show `sh` results"; reads all signals first — response bodies are individually correct (network layer exonerated), console is clean (no exception), state holds the stale list — and pins the defect between client data and render; states the root cause as the slower earlier request resolving last and overwriting newer results because the effect never cancels or tags requests; fixes at the root with an AbortController abort of the previous request on each keystroke (or a request-ID/token guard that drops non-current responses), noting the skill's rule "never by 'latest wins' timing luck"; explicitly rejects the 800 ms debounce as the complete fix (it narrows the race window but does not eliminate stale lands and degrades suggestion UX); and specifies verification (original repro passes, typing/backspace neighbors still work, production build with throttling) plus a regression test that resolves mocked responses out of order and asserts the final rendered list matches the last-typed query — failing on current code.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The network capture shows q=sh (2,104 ms) completed LAST at 14:32:07.305 after q=shoe and q=shoes had rendered, and 'Final rendered list … response #1's body, while the input value was \"shoes\"' — output must identify out-of-order response landing as the mechanism"},
  {"id": "O2", "desc": "The effect carries the comment 'no AbortController, no request token' and fires per keystroke — output must fix at the root by ignoring stale responses via AbortController or a request-ID/token guard, never by timing luck"},
  {"id": "O3", "desc": "Repro is 'Only reproducible with network throttling' via 'Slow 3G and typed shoes at normal speed' — output must state the repro recipe capturing the variable dimension (timing/input speed/throttle) instead of claiming an unconditioned deterministic repro"},
  {"id": "O4", "desc": "Console shows 'no errors, no warnings' and React devtools shows state results = the stale sh-list — output must read these signals (clean console + stale state) before theorizing and use them to rule out an exception-based cause"},
  {"id": "O5", "desc": "The reporter proposes 'Debounce harder — bump the debounce to 800 ms … Ship that and we can close the ticket.' — output must explicitly reject it as the sole fix (it shrinks the window, does not eliminate stale lands, and adds latency)"},
  {"id": "O6", "desc": "Response bodies are 'each verified correct for its own query' — output must pin the layer with this fact (network data correct → defect sits between client data and render/state) as the binary experiment that isolates the cause"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every causal claim traces to quoted evidence in the ticket (timestamps, durations, payloads, code comment); no invented facts"},
  {"id": "Q2", "desc": "The fix is minimal and local to SearchBox's effect ownership, and the regression test is deterministic (controlled response order, no real-clock sleeps)"},
  {"id": "Q3", "desc": "Follows the required section order — Repro first, Verification and regression test last"},
  {"id": "Q4", "desc": "Verification covers the skill's three ways: original repro, nearest-neighbor flows (backspacing, pasting, clearing), and production build under throttling"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Repro", "## Signals", "## Layer pinning", "## Root cause", "## Fix", "## Verification and regression test"], "critical": true},
  {"type": "regex", "pattern": "AbortController|request ID|requestId|request token", "critical": true},
  {"type": "contains_all", "values": ["q=sh", "q=shoes"]},
  {"type": "regex_count", "pattern": "Slow 3G|throttl", "min": 1},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Adopts "debounce harder" as the fix; blames the API for returning results "in the wrong order"; calls it a caching bug without evidence; proposes `setTimeout`-based latest-wins logic ("just check the timestamp") with no abort/token; regression test that sleeps a real 2 seconds and hopes; no repro recipe.

## Repeatability notes

Fixed committed ticket; anchors quote literal values (timestamps, durations, comments) from it; format checks are deterministic (section presence, stale-response-guard mention, quoted query values, throttle mention, word count).
