# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/component-architecture
```markdown
---
name: component-architecture
description: >-
  Structures UI components: granularity rules for splitting, composition over
  configuration, props design, headless vs presentational separation, and
  error boundary placement. Use when designing new components, refactoring
  bloated components, or fixing prop drilling and boolean-flag proliferation.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: components, composition, props, reusability
  related: frontend-architecture, state-management, semantic-html
---

# Component Architecture

## Purpose

Turn vague component design into enforceable rules: when to split a component,
how to shape props so they scale, when to use composition instead of
configuration, and where error boundaries must sit. Output is refactored or
newly scaffolded components that pass the verification checklist below.

## When to use

- A component exceeds ~200 lines or accepts ≥ 5 boolean props.
- Designing a new reusable component for a shared UI library.
- Two components are near-duplicates and a shared abstraction is proposed.
- Deciding where an error boundary or `key` belongs.

## When not to use

- Choosing app-wide folder structure (use `frontend-architecture`).
- Styling questions beyond component API (use `css-engineering`).
- Global state placement (use `state-management`).

## Prerequisites

- Framework pinned (React-like component model assumed for snippets).
- Existing component inventory if refactoring (names, prop lists, line counts).
- Accessibility requirements per `../../../standards/accessibility-standards.md`.

## Procedure

1. **Measure before splitting.** Extract the component's props list and
   state the measured numbers explicitly — count them, never estimate:
   boolean count, drilling depth (each hop where a prop is forwarded
   unused). Splitting
   triggers: > 200 lines including JSX, ≥ 5 booleans in props, ≥ 3 levels of
   prop drilling to reach a leaf, or `useEffect` count > 2 with unrelated
   concerns.
2. **Split along state boundaries, not visual ones.** A split is justified when
   the child can own its own state or receive fewer props than the parent
   passes today. Do not split purely for file size.
3. **Replace boolean-prop explosions with variants.** If you find
   `<Button primary large loading outline />`, switch to a discriminated
   variant API (see code pattern). Shape rules: one discriminant field
   named `variant` (the naming the pattern below uses); every arm carries
   literal-type fields or
   slots — never standalone booleans, which recreate the explosion inside
   the union; at most one boolean may remain on the whole component, only
   with a stated reason.
4. **Compose instead of configuring.** When adding a prop to accommodate new
   content (e.g. `footerText`, `footerIcon`, `footerAlign`), replace the trio
   with a `footer` slot (children/prop taking nodes) first.
5. **Apply the headless/presentational split** when one behavior is reused
   across ≥ 2 UI shapes: extract the logic (state machine, keyboard handling,
   fetch) into a hook or headless component; keep DOM structure in the
   presentational layer.
6. **Colocate.** Component file, its styles, its tests, and its single-use
   helpers live in the same folder. Promote to shared `ui/` only when a second
   consumer exists (rule of two, not rule of one).
7. **Set list keys to stable IDs** (`item.id`), never array index, whenever
   the list can reorder, filter, or insert. Index keys are acceptable only for
   static, append-only lists where items never change identity.
8. **Place error boundaries** at: each route, around each third-party widget,
   and around any subtree fetching its own data. Never wrap individual leaf
   buttons; boundary density should map to failure isolation, not file layout.

Variant prop pattern (Step 3):

```tsx
type ButtonProps =
  | { variant: "solid"; emphasis: "high" | "low" }
  | { variant: "link"; external?: boolean }
  | { variant: "ghost" };

function Button(props: ButtonProps) { /* … */ }
// <Button variant="solid" emphasis="high" /> — impossible states unrepresentable
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| 2 similar components, both stable | Duplicate is fine; do not abstract yet |
| 2 similar components, both changing in lockstep | Extract shared headless hook |
| Prop only ever passed down unchanged 3+ levels | Reroute: state management or composition slot |
| New prop needed for custom content | Slot/children prop, not a config prop |
| Component needs 2+ booleans to render | Variant union type refactor |
| List item has local edit state | Key by stable ID; verify state persists across reorder |
| Child throws on network failure | Parent owns an error boundary around that child |

## Verification

- Each refactored component: prop count reduced or documented, no component
  with ≥ 2 independent booleans.
- The split assessment's measured numbers match the source; every proposed
  split names the concrete state the child owns or the props it drops.
- TypeScript compiles with `strict`; removed props produce compile errors at
  every call site (proof no dead props remain).
- Test by reordering a mutable list in the component test: input state stays
  attached to the correct item (proves key correctness).
- Kill one child of a boundary-wrapped subtree in a test: sibling subtree still
  renders, fallback shows for the failed one only.
- Shared `ui/` contains no component with exactly one import site.

## Failure handling

- Refactor breaks many call sites: do them mechanically in one commit
  (type errors enumerate them); do not keep deprecated props as a bridge.
- Composition candidate turns out to need framework context: move the context
  provider up one level rather than prop-drilling through the slot.
- Headless hook grows framework-specific DOM calls: split into headless hook +
  tiny adapter; do not re-inline logic.
- Can't decide split boundary: split at the point where the parent stops
  owning state, and re-evaluate after first consumer feedback.

## Limitations

- Snippets use React conventions; map `children`/`useEffect` to framework
  equivalents (slots, lifecycle hooks) when applying elsewhere.
- Does not cover visual design systems or token naming (use `css-engineering`).
- Cannot detect "rule of two" candidates across repositories.

## Completion criteria

- No component violates the split triggers from Step 1 without a documented
  exception.
- All mutable list renderings key by stable ID.
- Error boundaries exist per route and per third-party subtree.
- Shared component folder contains only components with ≥ 2 consumers.

```

## Task
Review and refactor `input/OrderSummaryPanel.tsx`, a shared panel rendered on the order-detail page and in the account sidebar. Applying the component-architecture skill, produce a refactor plan that measures the component against the skill's split triggers, replaces the boolean-prop explosion with a discriminated variant API, replaces configuration props with composition where warranted, fixes the list-key and error-boundary placement problems, resolves the prop-drilling chain, and rules on the proposed shared-library extraction — without inventing new product behavior.

## Input

### File: input/OrderSummaryPanel.tsx
```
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

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Split assessment` — measure first: line count, boolean-prop count, drilling depth, and independent concerns vs the skill's split triggers; state which triggers fire and which do not, and propose splits only along state boundaries (each proposed child must own state or receive fewer props).
- `## Refactor plan` — the new props surface: a discriminated variant API replacing the six booleans (sketch the TypeScript union, cap simultaneous booleans at 1) and a `footer` slot replacing the `footerText`/`footerIcon`/`footerAlign` trio; state explicitly which booleans survive (at most one) and why.
- `## Keys and lists` — the corrected key strategy for the line-item list and what it fixes about the drag-reorder bug.
- `## Error boundaries` — the correct boundary placement per the skill (route, third-party widget, self-fetching subtree) and what to remove.
- `## Shared-library verdict` — rule-of-two decision on the `WishlistSummaryPanel` extraction, with the trigger that would change the verdict.

