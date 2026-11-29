# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/frontend-testing
```markdown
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

```

## Task
Review and rewrite the weak test suite `input/CartDrawer.test.tsx` (Vitest + Testing Library, jsdom). Applying the frontend-testing skill, produce the review: findings mapped to the skill's rules, rewritten tests that query by accessible role/name and mock at the network boundary, a keep/replace verdict per mock usage, and the pyramid plan including the missing pure-function test and the duplicate-coverage cleanup.

## Input

### File: input/CartDrawer.test.tsx
```
// src/features/cart/CartDrawer.test.tsx
// Suite for the cart drawer. Runner: Vitest + Testing Library (jsdom).
// NOTE from the last review: ../../lib/pricing.ts exports the pure
// function applyDiscounts(cart, promoCode) — it currently has NO tests.
import { vi, describe, it, expect } from "vitest";
import { render, fireEvent, waitFor } from "@testing-library/react";
import { CartDrawer } from "./CartDrawer";
import { CheckoutFlow } from "../checkout/CheckoutFlow";

vi.mock("../../api/client", () => ({
  getCart: vi.fn().mockResolvedValue({ items: [], total: 0 }),
  removeItem: vi.fn().mockResolvedValue({ ok: true }),
  fetchSuggestions: vi.fn().mockResolvedValue([]),
}));

describe("CartDrawer", () => {
  it("renders line items", async () => {
    const { container } = render(<CartDrawer />);
    expect(container.querySelector(".cart-line-item")).toBeTruthy();
    expect(container.querySelector(".cart-total")!.textContent).toContain("$0.00");
  });

  it("removes an item", async () => {
    const { container } = render(<CartDrawer />);
    fireEvent.click(container.querySelector(".remove-btn")!);
    await waitFor(
      () => expect(container.querySelector(".cart-line-item")).toBeNull(),
      { timeout: 5000 }
    );
    // also assert the api mock saw the right args
    const api = await import("../../api/client");
    expect(api.removeItem).toHaveBeenCalledWith("item-7");
  });

  it("shows suggestions after debounce", async () => {
    const { container } = render(<CartDrawer />);
    fireEvent.change(container.querySelector("input.cart-search")!, {
      target: { value: "shoes" },
    });
    await new Promise((r) => setTimeout(r, 2000)); // wait out the 300ms debounce
    const api = await import("../../api/client");
    expect(api.fetchSuggestions).toHaveBeenCalled();
  });

  it("full checkout flow across three pages", async () => {
    // Covers cart → address → payment in jsdom. NOTE: checkout.spec.ts in
    // the e2e suite covers the same flow in a real browser.
    const { container } = render(<CheckoutFlow />);
    fireEvent.click(container.querySelector(".btn-continue")!);
    fireEvent.change(container.querySelector(".address-line1")!, {
      target: { value: "1 Main St" },
    });
    fireEvent.click(container.querySelector(".btn-continue")!);
    fireEvent.click(container.querySelector(".btn-pay")!);
    await waitFor(() => expect(container.textContent).toContain("Order confirmed"));
  });
});

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Findings` — a table `Test | Finding | Rule | Fix direction`; reference tests by name and quote constructs in your own words, not by pasting code blocks from the input.
- `## Rewritten tests` — a single fenced ```tsx block containing at least: the line-items test querying by role/name; the remove-item test with an MSW-style HTTP interceptor mock (unhandled requests fail), asserting an observable outcome; the debounce test using fake timers (`vi.useFakeTimers()`) and waiting on observable state (`findBy*`), no real sleeps; and NO jsdom checkout tour (leave that to e2e).
- `## Mock boundary verdict` — one line per mock usage in the input: keep or replace, with the policy reason (network boundary vs module).
- `## Pyramid plan` — the level for each behavior: `applyDiscounts` as a unit test with no rendering and no mocks, cart interactions as integration, the checkout flow as the single e2e; plus the dedupe of the integration/e2e twin.

