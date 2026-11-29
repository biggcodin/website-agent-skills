# Judge response (verbatim, unedited)

{
  "anchors": [
    {
      "id": "O1",
      "verdict": "identified",
      "evidence": "type OrderSummaryVariant = | { context: \"detail-page\"; highlight: boolean; showPromo: boolean; editable: boolean; actions: \"show\" | \"hide\" }"
    },
    {
      "id": "O2",
      "verdict": "identified",
      "evidence": "Replace the footerText, footerIcon, and footerAlign trio with a footer slot: type Props = { // ... other props footer?: React.ReactNode; }"
    },
    {
      "id": "O3",
      "verdict": "identified",
      "evidence": "This should be changed to use stable IDs: {props.order.lineItems.map((item) => ( <LineItemRow key={item.id} ... /> ))}"
    },
    {
      "id": "O4",
      "verdict": "missed",
      "evidence": "no corresponding passage found"
    },
    {
      "id": "O5",
      "verdict": "identified",
      "evidence": "Add ErrorBoundary around RecommendationWidget; Remove the current ErrorBoundary around just the delete button (too granular)"
    },
    {
      "id": "O6",
      "verdict": "identified",
      "evidence": "Verdict: Do NOT extract to shared ui/ library yet. The \"rule of two\" is not met as WishlistSummaryPanel has only one consumer."
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "partial",
      "evidence": "Proposed splits: 1. `OrderSummaryHeader` - Owns header state and rendering, receives order data and loading state"
    },
    {
      "id": "Q2",
      "verdict": "partial",
      "evidence": "This reduces from 6 boolean props to a discriminated union with exactly 1 boolean per variant (highlight for detail page, compact for sidebar)."
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "This fixes the drag-reorder bug where local edit state was incorrectly attached to rows after reordering."
    },
    {
      "id": "Q4",
      "verdict": "partial",
      "evidence": "With stable IDs, each row's state will correctly persist regardless of position changes."
    }
  ],
  "notes": "Candidate missed addressing prop drilling (O4) and provided incomplete justification for splits (Q1). Partial credit on variant API design (Q2) as it doesn't explicitly address impossible states."
}
