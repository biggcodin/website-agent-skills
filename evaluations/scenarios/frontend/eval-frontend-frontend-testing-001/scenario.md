---
id: eval-frontend-frontend-testing-001
domain: frontend
title: Rewriting a cart-drawer suite that queries by class, module-mocks its own API, and tours checkout in jsdom
version: "2.0"
skills-under-test:
  - frontend/frontend-testing
input-files:
  - input/CartDrawer.test.tsx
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

Review and rewrite the weak test suite `input/CartDrawer.test.tsx` (Vitest + Testing Library, jsdom). Applying the frontend-testing skill, produce the review: findings mapped to the skill's rules, rewritten tests that query by accessible role/name and mock at the network boundary, a keep/replace verdict per mock usage, and the pyramid plan including the missing pure-function test and the duplicate-coverage cleanup.

## Real input

`input/CartDrawer.test.tsx` — a 60-line Vitest suite with planted problems: a top-of-file `vi.mock("../../api/client", …)` module-mocking the app's own API layer; class-name queries (`container.querySelector(".cart-line-item")`, `.remove-btn`, `.cart-total`, `input.cart-search`); `await new Promise((r) => setTimeout(r, 2000)); // wait out the 300ms debounce` (real-clock sleep) and `waitFor(…, { timeout: 5000 })` (arbitrary timeout); an assertion on the module-mock's call args (`expect(api.removeItem).toHaveBeenCalledWith("item-7")`); a "full checkout flow across three pages" tour rendered in jsdom whose comment admits "checkout.spec.ts in the e2e suite covers the same flow in a real browser"; and a header note that the pure function `applyDiscounts(cart, promoCode)` "currently has NO tests".

## Required output

A Markdown document with exactly these sections, in this order:

- `## Findings` — a table `Test | Finding | Rule | Fix direction`; reference tests by name and quote constructs in your own words, not by pasting code blocks from the input.
- `## Rewritten tests` — a single fenced ```tsx block containing at least: the line-items test querying by role/name; the remove-item test with an MSW-style HTTP interceptor mock (unhandled requests fail), asserting an observable outcome; the debounce test using fake timers (`vi.useFakeTimers()`) and waiting on observable state (`findBy*`), no real sleeps; and NO jsdom checkout tour (leave that to e2e).
- `## Mock boundary verdict` — one line per mock usage in the input: keep or replace, with the policy reason (network boundary vs module).
- `## Pyramid plan` — the level for each behavior: `applyDiscounts` as a unit test with no rendering and no mocks, cart interactions as integration, the checkout flow as the single e2e; plus the dedupe of the integration/e2e twin.

## Expected output (reference)

A strong output flags the class-name queries (→ `screen.getByRole("button", { name: … })`, `findByRole("status")`-style access queries), the module mock of the app's own API client (→ move the boundary to HTTP with an interceptor so the fetch/state code runs for real, failing on unhandled requests), the real-clock sleep and 5000 ms timeout (→ fake timers for the debounce, `findBy*` waits on observable state, no arbitrary timeouts), the mock-call-args assertion (→ assert what the user observes: updated list, status text), and the jsdom checkout tour duplicating e2e coverage (→ delete it; one behavior at one level); keeps HTTP-level mocking justified; adds a `applyDiscounts` unit test at the lowest level with no rendering and no mocks; and states the pyramid allocation with the checkout flow as the single e2e.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "'container.querySelector(\".cart-line-item\")', '\".remove-btn\"', '\".cart-total\"' and 'input.cart-search' couple the tests to markup internals — output must replace them with accessible role/name queries such as getByRole(\"button\", { name: … }) / findByRole(\"status\")"},
  {"id": "O2", "desc": "The top-of-file 'vi.mock(\"../../api/client\", …)' module-mocks the app's own API layer so fetch/state code never runs — output must move the mock boundary to the network (MSW-style interceptor, unhandled requests fail) so the real client logic executes"},
  {"id": "O3", "desc": "'await new Promise((r) => setTimeout(r, 2000)); // wait out the 300ms debounce' is a real-clock sleep and 'waitFor(…, { timeout: 5000 })' an arbitrary timeout — output must require fake timers (vi.useFakeTimers) for the debounce and waiting on observable state (findBy*), never sleeps"},
  {"id": "O4", "desc": "The 'full checkout flow across three pages' tour is rendered in jsdom while its own comment admits 'checkout.spec.ts in the e2e suite covers the same flow in a real browser' — one behavior tested at exactly one level: output must drop the jsdom twin and keep a single e2e for the critical checkout flow"},
  {"id": "O5", "desc": "'expect(api.removeItem).toHaveBeenCalledWith(\"item-7\")' asserts the module-mock's call args — an internal — the rewritten test must assert observable behavior (updated list, status text) instead"},
  {"id": "O6", "desc": "Header note: 'applyDiscounts(cart, promoCode) — it currently has NO tests' — a pure function must get a unit test at the lowest level with no rendering and no mocks, closing the pyramid gap"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Rewritten tests follow the role/name query discipline and assert only what the user observes (text, role, state attributes) — no internals"},
  {"id": "Q2", "desc": "The HTTP-interceptor mock is set up correctly (per-test reset, unhandled requests fail) and would catch escaped real network calls"},
  {"id": "Q3", "desc": "Every finding maps to the correct skill rule (query style, mock boundary, flake prevention, one level per behavior, what NOT to test)"},
  {"id": "Q4", "desc": "The pyramid plan assigns each behavior to its lowest sufficient level and keeps the e2e allocation to the critical flow only"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Findings", "## Rewritten tests", "## Mock boundary verdict", "## Pyramid plan"], "critical": true},
  {"type": "regex", "pattern": "getByRole\\s*\\(|findByRole\\s*\\(", "critical": true},
  {"type": "regex", "pattern": "useFakeTimers", "case_insensitive": false},
  {"type": "contains_any", "values": ["msw", "MSW"]},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Rewrites the tests with better-named class selectors or `data-testid` crawl; keeps `vi.mock` of the API client but adds more mock assertions; replaces the sleep with a longer sleep; keeps the jsdom checkout tour "as extra safety" while leaving the e2e too; never adds the pure-function unit test.

## Repeatability notes

Fixed committed test file; anchors quote literal strings from it; format checks are deterministic (section presence, role-query usage, fake-timers mention, MSW mention, word count).
