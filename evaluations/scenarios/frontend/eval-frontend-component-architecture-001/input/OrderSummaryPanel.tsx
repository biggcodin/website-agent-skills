// src/features/orders/OrderSummaryPanel.tsx
// Rendered on the order-detail page AND (compact) in the account sidebar.
// Tech-debt review notes are at the bottom of this file.
import { useState } from "react";
import { RecommendationWidget } from "../../shared/widgets/RecommendationWidget";
import { Section } from "./Section";
import { LineItemRow } from "./LineItemRow";
import { ErrorBoundary } from "./ErrorBoundary";
import { formatMoney } from "../../shared/lib/money";
import { useOrderDraft } from "./useOrderDraft";

type Props = {
  order: Order;
  compact: boolean;         // sidebar rendering squeezes padding/typography
  showPromoBanner: boolean; // marketing shows the banner only on detail page
  editable: boolean;        // detail page allows quantity editing
  isHighlighted: boolean;   // set when the panel is reopened from a toast
  isLoading: boolean;       // draft mutation in flight
  hideActions: boolean;     // print view hides all actions
  footerText?: string;
  footerIcon?: "info" | "warning" | "legal";
  footerAlign?: "left" | "center";
  onDelete?: (itemId: string) => void;
};

export function OrderSummaryPanel(props: Props) {
  const [expandedSection, setExpandedSection] = useState<string | null>(null);
  const draft = useOrderDraft(props.order.id);

  const footerIconNode =
    props.footerIcon === "warning" ? <WarningGlyph /> :
    props.footerIcon === "legal" ? <LegalGlyph /> : <InfoGlyph />;

  return (
    <section className={props.isHighlighted ? "panel panel--glow" : "panel"}>
      {props.showPromoBanner && <PromoBanner code={props.order.promoCode} />}
      <header>
        <h2>Order {props.order.number}</h2>
        {props.isLoading && <Spinner label="Saving draft" />}
      </header>

      {props.order.lineItems.map((item, idx) => (
        // rows are drag-reorderable in edit mode; new items are inserted
        // at the top and reordered rows keep position by index
        <LineItemRow
          key={idx}
          item={item}
          editable={props.editable}
          compact={props.compact}
          onDelete={props.onDelete}   // threaded down again inside Section → Row
        />
      ))}

      <Section title="Totals">
        <dl>
          <dt>Subtotal</dt>
          <dd>{formatMoney(props.order.subtotal)}</dd>
          <dt>Tax</dt>
          <dd>{formatMoney(props.order.tax)}</dd>
        </dl>
      </Section>

      <RecommendationWidget placement="order-summary" />
      {/* RecommendationWidget fetches /api/recommendations itself and has
          crashed in production twice this quarter (vendor code). */}

      {!props.hideActions && (
        <footer className={props.compact ? "footer--tight" : "footer"}>
          {props.footerText && (
            <p className={`footer__note footer__note--${props.footerAlign ?? "left"}`}>
              {footerIconNode}
              {props.footerText}
            </p>
          )}
          {props.editable && (
            <>
              <button onClick={() => draft.save()}>Save draft</button>
              <ErrorBoundary fallback={<span>Remove unavailable</span>}>
                <button onClick={() => props.onDelete?.(props.order.id)}>
                  Delete order
                </button>
              </ErrorBoundary>
            </>
          )}
        </footer>
      )}
    </section>
  );
}

/* ---- tech-debt review notes (2026-01-12) ----
 * 1. WishlistSummaryPanel.tsx is a near-copy of this component (86% similar
 *    lines). Someone proposed extracting a shared <SummaryPanel /> into the
 *    shared ui/ library. WishlistSummaryPanel currently has exactly one
 *    consumer: the wishlist page.
 * 2. props.onDelete is threaded Panel → Section → LineItemRow → ActionCell
 *    before it reaches the actual button. Nothing along the path uses it.
 * 3. QA found that after dragging row 2 to row 1 in edit mode, the quantity
 *    spinner of the first row keeps the previous row's local edit state.
 */
