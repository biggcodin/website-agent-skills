# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:07:10Z_

---

## Findings

| Test | Finding | Rule | Fix direction |
|------|---------|------|---------------|
| Renders line items | Uses `querySelector(".cart-line-item")` and `querySelector(".cart-total")` which couples test to implementation structure | Component tests should query by accessible role and name, not implementation artifacts | Rewrite to use `getByRole` and `getByLabelText` or similar accessible queries |
| Removes an item | Uses `querySelector(".remove-btn")` which couples test to implementation; uses `waitFor` with timeout and arbitrary sleep | Query by role/name; prevent flake by waiting for state/element, not arbitrary timeouts | Rewrite to use `getByRole` for remove button; wait for element disappearance with `findBy*` or polling |
| Removes an item | Mocks the API module directly to verify it was called | Mocks module instead of using HTTP boundary mocking | Replace with HTTP interceptor (MSW/route mock) to test network boundary |
| Shows suggestions after debounce | Uses `setTimeout` to wait out debounce timer | Tests with timers should use fake timers to prevent flakiness | Implement `vi.useFakeTimers()` and `vi.advanceTimersByTime()` |
| Shows suggestions after debounce | Uses `setTimeout` with arbitrary 2-second wait | Prevent flake by waiting for state/element, not arbitrary timeouts | Wait for suggestion appearance with `findBy*` |
| Full checkout flow | Tests checkout flow in jsdom (integration level) while e2e suite covers same flow | One behavior tested at exactly one level (its lowest sufficient level) | Remove this integration test; checkout flow should only be tested at e2e level |

## Rewritten tests
```tsx
// src/features/cart/CartDrawer.test.tsx
// Suite for the cart drawer. Runner: Vitest + Testing Library (jsdom).
import { vi, describe, it, expect } from "vitest";
import { render, fireEvent, waitFor } from "@testing-library/react";
import { CartDrawer } from "./CartDrawer";
import { http, HttpResponse } from "msw";
import { setupServer } from "msw/node";

// Setup MSW server for HTTP boundary mocking
const server = setupServer(
  http.get("/api/cart", () => {
    return HttpResponse.json({ items: [{ id: "item-7", name: "Test Item", price: 19.99 }], total: 19.99 });
  }),
  http.delete("/api/cart/item/:id", ({ params }) => {
    return HttpResponse.json({ ok: true });
  }),
  http.get("/api/suggestions", () => {
    return HttpResponse.json(["shoes", "boots", "sandals"]);
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe("CartDrawer", () => {
  it("renders line items", () => {
    server.use(
      http.get("/api/cart", () => {
        return HttpResponse.json({
          items: [
            { id: "item-1", name: "Test Item 1", price: 19.99 },
            { id: "item-2", name: "Test Item 2", price: 29.99 }
          ],
          total: 49.98
        });
      })
    );

    const { getByRole, getByText } = render(<CartDrawer />);
    
    expect(getByRole("listitem", { name: "Test Item 1" })).toBeInTheDocument();
    expect(getByRole("listitem", { name: "Test Item 2" })).toBeInTheDocument();
    expect(getByText("Total: $49.98")).toBeInTheDocument();
  });

  it("removes an item", async () => {
    const { getByRole, queryByRole } = render(<CartDrawer />);
    
    // Verify initial state
    expect(getByRole("listitem", { name: "Test Item" })).toBeInTheDocument();
    
    // Remove item
    const removeButton = getByRole("button", { name: "Remove item" });
    fireEvent.click(removeButton);
    
    // Wait for item to be removed from UI
    await waitFor(() => {
      expect(queryByRole("listitem", { name: "Test Item" })).not.toBeInTheDocument();
    });
    
    // Verify API was called with correct parameters
    expect(server.requests).toHaveLength(1);
    expect(server.requests[0].url).toContain("/api/cart/item/item-7");
    expect(server.requests[0].method).toBe("DELETE");
  });

  it("shows suggestions after debounce", async () => {
    vi.useFakeTimers();
    
    const { getByRole, findByRole } = render(<CartDrawer />);
    const searchInput = getByRole("searchbox");
    
    // Trigger search
    fireEvent.change(searchInput, { target: { value: "shoes" } });
    
    // Fast-forward timers
    vi.advanceTimersByTime(300);
    
    // Wait for suggestions to appear
    const suggestions = await findByRole("listbox", { name: "Search suggestions" });
    expect(suggestions).toBeInTheDocument();
    
    vi.useRealTimers();
  });
});
```

## Mock boundary verdict

- `getCart`: replace - should be mocked via HTTP boundary (MSW) rather than module mocking to test network layer
- `removeItem`: replace - should be mocked via HTTP boundary (MSW) to test network layer and verify correct request parameters
- `fetchSuggestions`: replace - should be mocked via HTTP boundary (MSW) to test network layer

## Pyramid plan

- Unit test level: Add test for `applyDiscounts` pure function with no rendering and no mocks
- Integration test level: Cart drawer interactions (rendering items, removing items, showing suggestions) with HTTP boundary mocking and real component logic
- E2E test level: Full checkout flow across three pages (remove the current integration test that duplicates this behavior)
- Dedupe: Remove the integration test for checkout flow as it duplicates the e2e behavior, violating the "one behavior tested at exactly one level" rule
