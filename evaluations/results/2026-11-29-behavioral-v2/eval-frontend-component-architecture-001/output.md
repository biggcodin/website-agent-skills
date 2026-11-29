# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:03:26Z_

---

## Split assessment

Line count: Approximately 60 lines of JSX, but the component serves multiple contexts and has state management concerns.

Boolean-prop count: 5 boolean props (`compact`, `showPromoBanner`, `editable`, `isHighlighted`, `isLoading`, `hideActions`) - this meets the ≥ 5 boolean trigger.

Prop drilling depth: 1 level (props are passed directly to LineItemRow, which then drills further to ActionCell, but that's outside this component).

Independent concerns: 
- State management (expandedSection, draft)
- Rendering logic for different contexts (compact vs full)
- Line item rendering
- Footer configuration
- Error handling

Split triggers that fire:
- ≥ 5 boolean props (6: compact, showPromoBanner, editable, isHighlighted, isLoading, hideActions)
- Potential prop drilling (though not directly within this component)

Proposed splits:
1. `OrderSummaryHeader` - Owns header state and rendering, receives order data and loading state
2. `OrderSummaryItems` - Manages line item rendering and state, receives order and editable/compact props
3. `OrderSummaryFooter` - Handles footer rendering and actions, receives configuration and action handlers

Each proposed child would either own its own state or receive fewer props than the parent passes today.

## Refactor plan

New discriminated variant API to replace boolean props:

```tsx
type OrderSummaryVariant = 
  | { 
      context: "detail-page";
      highlight: boolean;
      showPromo: boolean;
      editable: boolean;
      actions: "show" | "hide";
    }
  | { 
      context: "sidebar";
      compact: true;
      showPromo: false;
      editable: false;
      actions: "hide";
    };

type Props = {
  order: Order;
  variant: OrderSummaryVariant;
  onDelete?: (itemId: string) => void;
};
```

This reduces from 6 boolean props to a discriminated union with exactly 1 boolean per variant (highlight for detail page, compact for sidebar).

Footer composition replacement:
Replace the `footerText`, `footerIcon`, and `footerAlign` trio with a footer slot:

```tsx
type Props = {
  // ... other props
  footer?: React.ReactNode;
};
```

This allows complete customization of the footer while eliminating the need for configuration props.

## Keys and lists

The current line item list uses array index as key:
```tsx
{props.order.lineItems.map((item, idx) => (
  <LineItemRow key={idx} ... />
))}
```

This should be changed to use stable IDs:
```tsx
{props.order.lineItems.map((item) => (
  <LineItemRow key={item.id} ... />
))}
```

This fixes the drag-reorder bug where local edit state was incorrectly attached to rows after reordering. With stable IDs, each row's state will correctly persist regardless of position changes.

## Error boundaries

Current error boundary placement:
- Around the delete button only

Correct placement per the skill:
1. Route boundary: Not shown in the component, but should exist around the entire order detail page
2. Third-party widget boundary: The RecommendationWidget should be wrapped in its own error boundary
3. Self-fetching subtree boundary: Not applicable as the component itself doesn't fetch data

Changes to make:
- Add ErrorBoundary around RecommendationWidget
- Remove the current ErrorBoundary around just the delete button (too granular)
- Ensure route-level boundary exists (though not part of this component)

## Shared-library verdict

Current situation: WishlistSummaryPanel has exactly one consumer (the wishlist page) and is 86% similar to OrderSummaryPanel.

Verdict: Do NOT extract to shared ui/ library yet. The "rule of two" is not met as WishlistSummaryPanel has only one consumer.

Trigger that would change the verdict: If a second consumer for WishlistSummaryPanel emerges or if OrderSummaryPanel needs to be reused in a third context, then extraction to shared ui/ would be justified. Until then, maintain separate implementations with the opportunity to refactor later.
