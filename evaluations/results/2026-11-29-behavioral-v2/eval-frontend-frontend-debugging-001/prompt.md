# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/frontend-debugging
```markdown
---
name: frontend-debugging
description: >-
  Systematically debugs frontend issues: reproduce, bisect, instrument, fix,
  verify. Covers devtools workflows (breakpoints, network, performance panel),
  source maps, hydration mismatch, stale closures, race conditions, and
  layout thrashing. Use when a UI bug is reported or behavior differs from
  expectation and the cause is unknown.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: debugging, devtools, hydration, race-condition, source-maps
  related: frontend-testing, frontend-architecture, state-management
---

# Frontend Debugging

## Purpose

Replace guesswork with a fixed isolation method: reproduce deterministically,
bisect the suspect set, instrument minimally, fix at the root, verify the fix
and the absence of regressions. Output: fixed bug + reproduction recipe + a
regression test when feasible.

## When to use

- A reported UI bug, console error, or "works on my machine" divergence.
- Intermittent failures: flicker, duplicate requests, values lagging one
  render behind.
- Unexplained slow interactions or jank (performance panel workflow).
- Stack traces from minified production code (source maps).

## When not to use

- Build/config errors that fail before runtime — fix the error output.
- Test failures with deterministic seeds (use `frontend-testing`).
- Backend/API bugs: isolate first (Step 4 proves which side is wrong).

## Prerequisites

- Browser devtools; project's dev server and its error overlays.
- Source maps deployed for production builds (or ability to rebuild them).
- Environment parity data: browser versions, user role, data shape.

## Procedure

1. **Reproduce.** Record exact steps, inputs, environment. For intermittent
   bugs, capture the variable dimension first (timing? data? viewport? auth
   state?). No fix starts before reproduction is ≥ 50% of attempts.
2. **Read all signals before theorizing**: console (including grouped errors),
   network panel (status, payload, duplicates), React/Vue devtools state tree.
   Quote the actual values — many bugs die here (undefined vs "undefined",
   stale payload, double request).
3. **Bisect the suspect set.** Halve the possible causes: disable recent
   commits (`git bisect` for regressions), strip feature flags, replace
   half the pipeline with hardcoded data (mock the API → if bug persists, it
   is client-side; if gone, it is data).
4. **Pin the layer** with one binary experiment at each boundary:
   network → client code: does the response contain correct data?
   client data → render: is state correct at render time (log in component
   body, not in effects)?
   render → browser: is the DOM correct while the paint is wrong (CSS)?
5. **Instrument minimally.** Prefer breakpoints/`debugger` over logs. Use
   conditional breakpoints on hot paths; logpoints for state over time
   (they do not pause execution). One hypothesis per instrumentation round.
6. **Fix at the root**, not the symptom: if a stale closure causes a wrong
   value, fix the dependency/effect ownership — do not add a ref mirror.
7. **Verify three ways**: original repro passes; the 2–3 nearest neighbor
   flows still work; fix survives hard reload and production build (not only
   dev mode).
8. **Write the regression test** when a deterministic repro exists (see
   `../../../standards/testing-standards.md`); otherwise file the repro
   recipe in the PR description.

## Decision guidance

Devtools quick map (Steps 2–5):

| Symptom | Panel | What to look at |
|---------|-------|-----------------|
| Wrong data shown | Network | Response body, status, request count, timing |
| Value "one step behind" | Sources | Breakpoint at state write; call stack of setter |
| UI freezes/janks | Performance | Long tasks > 50 ms, forced reflow rows |
| Broken styles | Elements | Computed tab: which rule won, from which file/layer |
| Minified stack trace | Sources + sourcemaps | Mapped frame; verify `.map` loads (no 404) |
| Crash only in production | Sources | Local overrides to run prod bundle locally |

## Category playbooks

**Hydration mismatch** (server HTML ≠ client first render): read the diff in
the error overlay; the differing node shows both trees. Causes ranked: Date/
random values at render, browser-only APIs (`window`) in render path, invalid
HTML nesting repaired by the parser (`<div>` inside `<p>`), locale/timezone
divergence. Fix: move the nondeterminism behind an effect + `mounted` flag or
render it server-invariant.

**Stale closure** (callback/effect sees old state): breakpoint the callback;
inspect the captured variable vs current state. If they differ, the closure
was created before the update. Fix: move the value into the effect dependency
list, read from the store inside the callback, or restructure with
`useRef` only for truly immutable identity needs.

**Race condition** (responses land out of order): network panel shows both
requests; the slower earlier request resolved last and won. Reproduce by
throttling ("Slow 3G") and varying query input speed. Fix: ignore stale
responses via request ID/token or AbortController — never by "latest wins"
timing luck.

**Layout thrashing** (scroll/resize handler reading layout then writing it):
Performance panel shows alternating purple (recalc) and green (layout) rows.
Fix: batch all reads before all writes, or move to `ResizeObserver` +
`requestAnimationFrame`.

## Verification

- Deterministic repro executes 10× without failure (or documented as
  nondeterministic with the trigger recorded).
- Network panel: no duplicate requests on the fixed flow.
- Performance profile of the fixed interaction: no long task > 50 ms on the
  recorded trace (thresholds per
  `../../../references/core-web-vitals-thresholds.md`).
- Regression test added and green; full suite green.
- Fix verified on a production build with sourcemaps resolving.

## Failure handling

- Cannot reproduce: build a minimal reproduction (strip code until the bug
  appears or disappears — that is the bisect). Report honestly what could not
  be reproduced and what was instrumented to observe it in production
  (error boundary + telemetry, with the user's consent scope).
- Source maps missing/404: rebuild the same commit with sourcemaps; never
  debug minified code by eye.
- Multiple bugs found: fix and verify one, commit, then continue with the
  next — no mixed commits.
- Suspected framework/compiler bug: prove with a minimal repro outside the
  app before claiming it; 95% of "framework bugs" are app-side.

## Limitations

- Browser-specific rendering quirks need the actual browser/OS, not emulation.
- Cannot diagnose server-side errors beyond the HTTP surface.
- Performance debugging of sub-frame animations needs tracing tools beyond
  the generic performance panel workflow.

## Completion criteria

- Root cause identified with evidence (quoted values/stack/profile), fix
  minimal and local, repro + neighbors verified, regression test or recorded
  repro recipe, no new duplicate requests or long tasks introduced.

```

## Task
Investigate BUG-4107 (`input/autocomplete-race-bug.md`): search suggestions sometimes show results for an earlier prefix of the query. Applying the frontend-debugging skill, produce the investigation record: a deterministic repro, the signals you read and what they show, the experiment that pins the failing layer, the root cause, the root-level fix (explicitly rejecting the reporter's "debounce harder" suggestion as the complete fix), and the verification plan plus regression test.

## Input

### File: input/autocomplete-race-bug.md
```
# BUG-4107 — Search suggestions sometimes show results for a previous query

**Reporter:** Dana W. (support escalation from a power user)
**Component:** `SearchBox` (catalog header autocomplete)
**Severity:** P2 — intermittent, a few reports per day
**Environment:** production; more reports from users on slow connections

## What happens

While typing quickly in the catalog search box, the suggestion list
sometimes shows suggestions for an earlier (shorter) prefix of the query
and keeps them on screen. Typing one more character "fixes" it. No console
errors are produced.

## Reproduction status

Only reproducible with network throttling. Dana: "I set the devtools
throttle to Slow 3G and typed 'shoes' at normal speed — after the list
settled it showed results for 'sh'. Without throttling I cannot trigger
it."

## Network capture (devtools, one repro)

| # | Request                 | Started      | Completed    | Duration |
|---|-------------------------|--------------|--------------|----------|
| 1 | GET /api/search?q=sh    | 14:32:05.201 | 14:32:07.305 | 2,104 ms |
| 2 | GET /api/search?q=shoe  | 14:32:05.612 | 14:32:06.224 |   612 ms |
| 3 | GET /api/search?q=shoes | 14:32:05.988 | 14:32:06.376 |   388 ms |

Response bodies (each verified correct for its own query):

- #1 → `["shark fins", "shift knobs", "shelving"]`
- #2 → `["shoes men", "shoes women", "shoe racks"]`
- #3 → `["shoes men", "shoes women", "shoes kids", "shoe care"]`

Final rendered list on screen after 14:32:07.305: `["shark fins",
"shift knobs", "shelving"]` — i.e. response #1's body, while the input
value was "shoes". Request #1 completed LAST and its response won.

## Console / React devtools at the moment of the wrong list

- Console: no errors, no warnings.
- React devtools: `SearchBox` props `query: "shoes"`, state
  `results: ["shark fins", "shift knobs", "shelving"]`.

## Code (current)

```tsx
// src/components/SearchBox.tsx (excerpt)
useEffect(() => {
  if (query.length < 2) return;
  fetch(`/api/search?q=${encodeURIComponent(query)}`)
    .then((res) => res.json())
    .then((data) => setResults(data));
  // no AbortController, no request token
}, [query]);
```

## Reporter's suggested fix

"Debounce harder — bump the debounce to 800 ms and this window mostly
disappears. Ship that and we can close the ticket."

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Repro` — the deterministic reproduction recipe capturing the variable dimension (throttling + input speed), stated so anyone can trigger the wrong list on demand.
- `## Signals` — what the console, network panel, and state tree show, quoting the actual values (timestamps, durations, payloads) and what each rules out.
- `## Layer pinning` — the binary experiment(s) that isolate the layer: network → client data → render, with the expected observation at each boundary.
- `## Root cause` — the mechanism stated precisely from the evidence (out-of-order response landing), including why the state ends up stale.
- `## Fix` — the root-level fix (ignore stale responses via AbortController or a request-ID token), with an explicit rejection of "debounce harder" as the sole fix and what a debounce does/does not change.
- `## Verification and regression test` — the three-way verification (repro, neighbor flows, production build) and the deterministic regression test (mocked out-of-order responses) that fails on current code.

