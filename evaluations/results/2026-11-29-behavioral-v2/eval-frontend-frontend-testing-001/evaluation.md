# Evaluation record: eval-frontend-frontend-testing-001

- **Scenario**: Rewriting a cart-drawer suite that queries by class, module-mocks its own API, and tours checkout in jsdom
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: frontend/frontend-testing
- **Executed (UTC)**: 2026-11-29T20:07:10Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: getByRole(
- [PASS] regex: useFakeTimers
- [PASS] contains_any: present: ['msw', 'MSW']
- [PASS] word_count_between: words=699, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Uses `querySelector(".cart-line-item")` and `querySelector(".cart-total")` which couples test to implementation structure |
| O2 (CRITICAL) | identified | 1.0 | Mocks the API module directly to verify it was called | Mocks module instead of using HTTP boundary mocking |
| O3 | identified | 1.0 | Uses `setTimeout` to wait out debounce timer | Tests with timers should use fake timers to prevent flakiness |
| O4 | identified | 1.0 | Tests checkout flow in jsdom (integration level) while e2e suite covers same flow | One behavior tested at exactly one level |
| O5 | identified | 1.0 | Wait for item to be removed from UI | Verify API was called with correct parameters |
| O6 | identified | 1.0 | Unit test level: Add test for `applyDiscounts` pure function with no rendering and no mocks |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | expect(getByRole("listitem", { name: "Test Item 1" })).toBeInTheDocument() | getByRole("button", { name: "Remove item" }) |
| Q2 | identified | 1.0 | Setup MSW server for HTTP boundary mocking | server.resetHandlers() | expect(server.requests[0].url).toContain("/api/cart/item/item-7") |
| Q3 | identified | 1.0 | Query by role/name; prevent flake by waiting for state/element | Mocks module instead of using HTTP boundary mocking |
| Q4 | identified | 1.0 | Unit test level: Add test for `applyDiscounts` pure function | Integration test level: Cart drawer interactions | E2E test level: Full checkout flow |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
