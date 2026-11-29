---
name: frontend-testing
description: >-
  Structures frontend test suites: test pyramid ratios, component testing
  patterns, accessibility role-based queries, mocking boundaries, visual
  regression, and flaky test prevention. Use when writing UI tests, setting
  up a component/e2e suite, or fixing flaky and over-mocked tests.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: testing, vitest, playwright, accessibility-queries, flakiness
  related: frontend-debugging, component-architecture, typescript-practices
---

# Frontend Testing

## Purpose

Produce a UI test suite that catches real user-facing breakage at the lowest
possible level: unit/integration/e2e in a deliberate ratio, component tests
written the way users interact (by role, not by class name), mocks only at
genuine boundaries, and flake prevented by rule rather than retried by hope.

## When to use

- Adding tests for a component, hook, page, or user flow.
- Setting up or rebalancing a suite (too slow, too flaky, too brittle).
- Choosing what to mock for a given test.
- Reviewing PRs with tests asserting implementation details.

## When not to use

- Pure-logic library tests without UI (follow `../../../standards/testing-standards.md`).
- Manual QA sign-off or exploratory testing.
- Performance benchmarking (use profiling workflows in `frontend-debugging`).

## Prerequisites

- Test runner pinned (Vitest/Jest) + component renderer (Testing Library) +
  e2e runner (Playwright or equivalent).
- A deterministic environment: fixed clock/seed utilities, offline network
  interception tooling (MSW or runner's route mocking).

## Procedure

1. **Allocate by pyramid.** Target ratio per feature (by test count):
   ~70% unit (pure functions, hooks, reducers), ~25% integration (component
   or page rendered with real child components, network mocked), ~5% e2e
   (full app, real browser, only critical flows). Never "e2e everything".
2. **Pick the level per behavior**: state machines/transforms → unit;
   "user fills form and submits and list updates" → integration; "checkout
   completes across three pages" → e2e. One behavior tested at exactly one
   level (its lowest sufficient level).
3. **Write component tests as the user would operate.** Query by accessible
   role and name; never by implementation artifacts:

```tsx
// Good: queries mirror how users and assistive tech find elements
await user.click(screen.getByRole("button", { name: "Add to cart" }));
expect(await screen.findByRole("status")).toHaveTextContent("Added");

// Bad: couples test to markup structure
expect(wrapper.find(".btn-primary").simulate("click"));
```

4. **Set the mock boundary at the network, not the module.** Mock HTTP with a
   request interceptor (MSW/route fixtures) so the fetch layer and state code
   run for real. Mock modules (vi.mock) only for: browser-only APIs, timers,
   third-party SDKs, or expensive non-UI subsystems — never to stub your own
   components in integration tests.
5. **Stub the browser clock** in any test touching timers, debounces, or
   auth-token expiry (`vi.useFakeTimers()`); real-clock sleeps are the #1
   flake source.
6. **Prevent flake by rule**: no arbitrary `waitFor` timeouts — wait for a
   state or element (`findBy*`, poll with condition); no ordering assumptions
   between network responses; unique selectors per test; reset (not just
   clean) DB/interceptors per test; run the suite twice locally before
   merging new suites.
7. **Add visual regression** only for stable, token-driven surfaces: capture
   at 2–3 viewport widths, diff against approved baselines, fail on > 0.1%
   pixel delta. Baselines live in the repo and update only via explicit
   `--update-snapshots` review.
8. **Assert behavior, not internals**: expect what the user observes
   (text, role, state attributes, URL) — not component state, prop values, or
   internal class names.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Pure reducer/selector/util added | Unit test, no rendering, no mocks |
| Form + validation + submit flow | Integration test with MSW; real form logic |
| Payment/checkout/auth critical path | One e2e test, happy path + top failure |
| Component with 5 visual variants | Storybook-style story + visual snapshot, not 5 DOM tests |
| Test needs internal state inspection | Rewrite to observe behavior; if impossible, the component is untestable — fix it |
| Third-party widget in flow | Module-mock it in integration; keep one real e2e with test credentials |
| Flaky test in CI | Quarantine immediately; fix root cause within the sprint; never permanent retry masks |

## What NOT to test (Step 8 companion)

- Library internals (does router work) and third-party CSS behavior.
- Exact markup structure, inline styles, internal prop drilling.
- Trivial glue (a component that only renders its props once).
- Things covered twice: a behavior with an e2e test does not need an
  integration twin asserting the same observable outcome.

## Verification

- Pyramid ratio within ±10% of targets on the last `--coverage` run; e2e
  suite wall time < 10 min for the full run.
- New suite passes twice consecutively locally and twice in CI (flake gate).
- Grep test files: no `querySelector`/class-name assertions in Testing
  Library suites; no `test.timeout`-based waits; no `sleep(` outside fake
  timers.
- Mutation spot-check: flip one condition in the component → exactly the
  intended tests fail (proves assertions are attached to behavior).
- Visual diffs reviewed: baselines updated only with a reviewed diff image.

## Failure handling

- Test fails only in CI: diff environment (timezone, viewport, GPU, CPU
  throttle) first; pin those variables in the test setup, then rerun.
- Interception misses a request (real network escapes): fail the test on
  unhandled requests (`onUnhandledRequest: "error"`), add the route — never
  silently passthrough.
- Snapshot too brittle: stop diffing full DOM; switch to role/behavior
  assertions, snapshot only stable public output.
- e2e selector breakage: selectors must target accessible names or
  `data-testid` owned by the app team; coordinate, do not crawl DOM.
- Suite slowdown > 20% week-over-week: profile the slowest 5 tests, parallelize
  or demote from PR-gate to nightly.

## Limitations

- Visual regression needs stable baselines; high-churn designs generate
  noise — skip it until tokens stabilize.
- True mobile/safari rendering differences need device farm runs, not
  desktop emulation.
- Coverage % is not a quality gate; it only locates untested files.

## Completion criteria

- Tests exist at the pyramid level chosen per Step 2, one level per behavior.
- Queries by role/name; network-mocked at HTTP boundary; fake timers on time.
- New suite green twice locally and in CI; zero quarantine debt introduced.
- Every critical user flow has one e2e; no duplicate-level coverage.
