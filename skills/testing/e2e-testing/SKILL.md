---
name: e2e-testing
description: >-
  Builds dependable end-to-end tests: critical-journey scope selection,
  stable selector strategy, explicit waiting without arbitrary sleeps, test
  data setup and teardown, idempotent parallel runs, cross-browser matrix
  decisions, and flake diagnosis. Use when writing browser or UI tests,
  automating smoke suites, or fixing flaky E2E failures.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: e2e, browser-tests, selectors, flakiness, smoke
  related: test-planning, unit-integration-testing, regression-testing, qa-process, debugging-methodology
---

# End-to-End Testing

Keeps E2E tests few, fast, and trustworthy: they protect the critical user
journeys that unit and integration tests cannot see across, without turning
into a flaky maintenance sink.

## When to use

- Adding browser/UI tests for a user-facing flow.
- Deciding which flows deserve E2E coverage.
- Fixing flaky E2E failures or a slow suite.
- Planning the cross-browser/device matrix for a release.

## When not to use

- Testing business logic or service contracts — use
  `unit-integration-testing`.
- Re-running broad suites before a release — use `regression-testing`.
- Designing gates or triage around the suite — use `qa-process`.

## Prerequisites

- The system runs in an isolated environment with seeded test data.
- A browser automation tool is available (Playwright, Cypress, Selenium —
  any is fine; principles are tool-agnostic).
- Test users/accounts exist for each role involved in the journeys.
- Standards: ../../../standards/testing-standards.md.

## Procedure

1. **Select critical journeys only.** Cap the E2E suite at the 5-10 flows
   that would cause support incidents or revenue loss if broken (signup,
   login, checkout, core write action, password reset). Every addition
   beyond the cap needs a written reason; push everything else down a level.
2. **Choose selectors by stability priority:**
   1. Accessible role + name (`getByRole("button", { name: "Checkout" })`).
   2. Label or placeholder association.
   3. `data-testid` attribute (add it if absent; never overload class names).
   4. Text content — last resort, copy changes break it.
   Never use generated CSS/XPath paths or `nth-child` chains.
3. **Wait for state, never for time.** Replace every arbitrary sleep with a
   condition: element visible/enabled, response received, URL changed,
   spinner detached. A `sleep(3000)` is a flake being scheduled.
4. **Set up data explicitly.** Create test data through the API or a
   seeding script — not by clicking through the UI. Names unique per run
   (`user-${runId}@test.example`) so parallel runs never collide.
5. **Isolate rather than clean up.** Prefer per-run isolation (fresh user,
   fresh namespace) over teardown scripts that fail mid-run and leave
   garbage behind.
6. **Make runs idempotent.** Same test + same seed = same result. No
   reliance on run order, leftover state, or "run this one first".
7. **Decide the browser matrix from analytics, not ambition.** Tier 1 =
   browsers covering ~90% of real users (run every PR); tier 2 = the rest
   (nightly or weekly). Mobile: smoke the top journey under one device
   emulation profile.
8. **Diagnose flake before retrying it.** On failure, work the checklist
   below in order. Fix the cause; retries above 1-2 hide disease.

### Flake diagnosis checklist

- [ ] Re-run the failed test alone — does it pass?
- [ ] Re-run the whole suite — does it pass in the same environment?
- [ ] Is the assertion made on state that transitions (loading → loaded)?
- [ ] Did another test this run create the same record or name?
- [ ] Does the failure correlate with slow CI runners (timing)?

## Decision guidance

| Situation                              | Action                                        |
|----------------------------------------|-----------------------------------------------|
| New flow requested in E2E              | Try to cover at integration level first       |
| Third-party payment/SSO step           | Stub at the boundary; contract-test instead   |
| Visual layout risk                     | Screenshot diff (see `regression-testing`)    |
| Long wizard flow                       | Split per step; share state via API setup     |
| Auth needed in every test              | Reuse saved session state; log in once        |
| Flaky test found                       | Quarantine with an owner and a due date       |

## Verification

- Suite finishes < 10 minutes in CI and passes 3 consecutive nightly runs.
- Zero arbitrary sleeps (`sleep`, `waitForTimeout`) anywhere in the suite.
- Two suites can run concurrently against one environment without
  collisions.
- Every test creates its own data, namespaced by run.

## Failure handling

- Environment down: mark the suite skipped with a reason — do not leave red
  CI overnight for people to ignore.
- Flaky test with unclear cause: quarantine (still runs, failure does not
  gate), open a ticket with the checklist filled in, due within one sprint.
- Feature change breaks selectors: update roles/`data-testid` inside the
  feature PR — selector maintenance travels with the change that caused it.

## Limitations

- E2E proves a journey works in one browser on one day — not correctness of
  the underlying logic.
- Stubbed third parties drift from real behavior; re-verify against sandbox
  environments before major releases.
- E2E cannot replace exploratory testing for usability problems.

## Completion criteria

- Selected journeys documented with owner and business reason.
- No sleeps, no shared fixed accounts, no run-order dependencies.
- Flake rate over the last 30 runs < 1% (metric defined in `qa-process`).
- Browser matrix recorded and reviewed against current analytics.

## References

- ../../../standards/testing-standards.md
