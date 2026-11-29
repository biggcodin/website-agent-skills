# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:33:16Z_

---

## Split assessment

- **Line count**: The component is approximately 65 lines, which is well below the 200-line threshold for splitting.
- **Boolean-prop count**: The component accepts 6 boolean props: `compact`, `showPromoBanner`, `editable`, `isHighlighted`, `isLoading`, and `hideActions`. This exceeds the ≥ 5 boolean threshold.
- **Drilling depth**: The `onDelete` prop is drilled from Panel → Section → LineItemRow → ActionCell (3 levels), which meets the ≥ 3 levels threshold.
- **Independent concerns**: The component handles order display, line item rendering, totals display, recommendation widget integration, and footer actions. The `useOrderDraft` hook and `expandedSection` state suggest independent concerns around order editing and UI expansion.

**Triggers fired**:
- ≥ 5 boolean props (6 present) - **FIRES**
- ≥ 3 levels of prop drilling to reach a leaf (3 levels present) - **FIRES**

**Proposed splits**:
1. **OrderSummaryPanel** (parent) → **OrderSummary** (child)
   - Split along state boundaries: The child would own the `expandedSection` state and handle section expansion/collapse logic.
   - The child would receive fewer props: `order`, `compact`, `showPromoBanner`, `editable`, `isHighlighted`, `isLoading`, `hideActions`, `footer` slot, `onDelete`
   - The parent would become a thin wrapper handling the order ID and draft logic

2. **OrderSummary** → **OrderFooter** (child)
   - Split along visual boundaries with state: The child would own the footer state and rendering.
   - The child would receive: `compact`, `editable`, `hideActions`, `footer` slot, `onDelete`
   - This would eliminate prop drilling for footer-specific actions

## Refactor plan

**New props surface with discriminated variant API**:

```tsx
type OrderSummaryPanelProps = 
  | { 
      view: "detail"; 
      promo: "show" | "hide";
      edit: "enabled" | "disabled";
      highlight: boolean;
      loading: boolean;
      actions: "show" | "hide";
    }
  | { 
      view: "sidebar"; 
      promo: "hide"; // sidebar never shows promo
      edit: "disabled"; // sidebar never allows editing
      highlight: boolean;
      loading: boolean;
      actions: "hide"; // sidebar never shows actions
    };

interface FooterSlotProps {
  children?: React.ReactNode;
  align?: "left" | "center";
  icon?: "info" | "warning" | "legal";
}

type OrderSummaryPanelProps = {
  order: Order;
  view: "detail" | "sidebar";
  highlight: boolean;
  loading: boolean;
  onDelete?: (itemId: string) => void;
  footer?: FooterSlotProps;
};
```

**Booleans that survive**:
- `highlight: boolean` - This is the only boolean that remains, justified because it represents a binary visual state (glow effect) that doesn't lead to combinatorial explosion.

**Configuration replaced with composition**:
- The `footerText`, `footerIcon`, and `footerAlign` trio is replaced with a `footer` slot that accepts React nodes and optional alignment/icon props.

## Keys and lists

**Current key strategy**: The line items are keyed by array index (`key={idx}`), which causes the drag-reorder bug where local edit state gets mixed between rows when they're repositioned.

**Corrected key strategy**: Key by stable ID (`key={item.id}`) since the list is reorderable and items can be inserted/removed.

**What this fixes**: When rows are reordered, each row will maintain its state because React will associate the state with the item's ID rather than its position in the array. This resolves the bug where the quantity spinner of the first row keeps the previous row's local edit state after reordering.

## Error boundaries

**Current placement**: Only around the delete button in the footer.

**Correct placement per skill**:
1. Around the `RecommendationWidget` (third-party widget that has crashed in production)
2. Around the entire component if it's rendered on a route (order-detail page)
3. No need for a boundary around the delete button specifically since it's part of the larger component

**What to remove**: The current ErrorBoundary around just the delete button can be removed since it's too granular. The boundary should be placed at the route level and around the RecommendationWidget.

## Shared-library verdict

**Rule-of-two decision**: Do NOT extract a shared `<SummaryPanel />` into the shared ui/ library at this time.

**Reasoning**: 
- WishlistSummaryPanel currently has exactly one consumer (the wishlist page)
- The components are 86% similar but not identical enough to warrant extraction
- The skill's "rule of two" requires at least two consumers before promoting to shared ui/
- The differences in props and behavior between the two components suggest they may evolve differently

**Trigger that would change the verdict**: If WishlistSummaryPanel gains a second consumer (e.g., checkout page or order history), then extraction would become appropriate. At that point, the common patterns could be abstracted into a shared component while maintaining specific behaviors through variant props or composition slots.
