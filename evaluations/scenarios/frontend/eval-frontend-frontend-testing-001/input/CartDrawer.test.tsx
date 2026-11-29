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
