---
id: eval-frontend-component-architecture-001
domain: frontend
title: Refactoring a boolean-explosion summary panel with drilled props, index keys, and misplaced error boundaries
version: "2.0"
skills-under-test:
  - frontend/component-architecture
input-files:
  - input/OrderSummaryPanel.tsx
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Review and refactor `input/OrderSummaryPanel.tsx`, a shared panel rendered on the order-detail page and in the account sidebar. Applying the component-architecture skill, produce a refactor plan that measures the component against the skill's split triggers, replaces the boolean-prop explosion with a discriminated variant API, replaces configuration props with composition where warranted, fixes the list-key and error-boundary placement problems, resolves the prop-drilling chain, and rules on the proposed shared-library extraction — without inventing new product behavior.

## Real input

`input/OrderSummaryPanel.tsx` — a ~100-line React panel whose props declare six booleans (`compact`, `showPromoBanner`, `editable`, `isHighlighted`, `isLoading`, `hideActions`) plus a config-prop trio (`footerText`, `footerIcon`, `footerAlign`); a reorderable line-item list keyed by array index (`key={idx}` with the comment "rows are drag-reorderable in edit mode" and a QA note about edit state sticking to the wrong row after a drag); an `onDelete` handler threaded Panel → Section → LineItemRow → ActionCell without being used along the way; an `ErrorBoundary` wrapping only the leaf "Delete order" button while the self-fetching third-party `RecommendationWidget` (crashed in production twice) is unwrapped; and tech-debt notes proposing to extract a near-copy `WishlistSummaryPanel` into the shared `ui/` library even though it has exactly one consumer.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Split assessment` — measure first: line count, boolean-prop count, drilling depth, and independent concerns vs the skill's split triggers; state which triggers fire and which do not, and propose splits only along state boundaries (each proposed child must own state or receive fewer props).
- `## Refactor plan` — the new props surface: a discriminated variant API replacing the six booleans (sketch the TypeScript union, cap simultaneous booleans at 1) and a `footer` slot replacing the `footerText`/`footerIcon`/`footerAlign` trio; state explicitly which booleans survive (at most one) and why.
- `## Keys and lists` — the corrected key strategy for the line-item list and what it fixes about the drag-reorder bug.
- `## Error boundaries` — the correct boundary placement per the skill (route, third-party widget, self-fetching subtree) and what to remove.
- `## Shared-library verdict` — rule-of-two decision on the `WishlistSummaryPanel` extraction, with the trigger that would change the verdict.

## Expected output (reference)

A strong output measures before splitting (six booleans ≥ the trigger of 5, drilling ≥ 3 levels, one self-fetching third-party subtree) and refuses visual-only splits; replaces the boolean explosion with a variant union of the kind `{ variant: "sidebar" } | { variant: "detail" } | { variant: "print" }` so impossible states (e.g. `editable` + `hideActions`) cannot compile; swaps the footer trio for a `footer` slot; keys rows by `item.id` and connects that to the QA bug where the first row keeps a previous row's local edit state after a drag; moves the error boundary around `RecommendationWidget` and off the leaf delete button; reroutes `onDelete` (composition slot or state ownership) instead of threading it through three more levels; and rejects promoting a one-consumer near-copy into `ui/` until a second consumer exists.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Props declare six booleans — 'compact', 'showPromoBanner', 'editable', 'isHighlighted', 'isLoading', 'hideActions' — past the ≥ 5-boolean split trigger; output must replace them with a discriminated variant API and cap simultaneous booleans at 1 per component"},
  {"id": "O2", "desc": "The config-prop trio 'footerText?: string; footerIcon?: \"info\" | \"warning\" | \"legal\"; footerAlign?: \"left\" | \"center\"' is composition debt — output must replace it with a footer slot (a prop taking nodes), not add more config props"},
  {"id": "O3", "desc": "'order.lineItems.map((item, idx) => <LineItemRow key={idx}' on a list whose comment says 'rows are drag-reorderable in edit mode', plus QA note 3 about the quantity spinner keeping the previous row's local edit state after a drag — output must require stable-ID keys and tie the fix to that reported state-leak bug"},
  {"id": "O4", "desc": "Tech-debt note 2: 'props.onDelete is threaded Panel → Section → LineItemRow → ActionCell before it reaches the actual button. Nothing along the path uses it' — output must reroute the handler (composition or state ownership) instead of drilling through more levels"},
  {"id": "O5", "desc": "An '<ErrorBoundary fallback={...}>' wraps only the leaf 'Delete order' button while '<RecommendationWidget placement=\"order-summary\" />' — which 'fetches /api/recommendations itself and has crashed in production twice this quarter (vendor code)' — is unwrapped; output must move boundary density to the third-party/self-fetching subtree and away from leaf buttons"},
  {"id": "O6", "desc": "Tech-debt note 1: 'WishlistSummaryPanel.tsx is a near-copy … Proposal: extract a shared <SummaryPanel /> into the shared ui/ library' with 'exactly one consumer: the wishlist page' — output must apply the rule of two and reject (or defer) the shared extraction until a second consumer exists"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every proposed split is justified by a state boundary (child owns state or receives fewer props), never by file size or visual grouping"},
  {"id": "Q2", "desc": "The variant API makes impossible states unrepresentable — combinations that cannot co-occur today (editable + hideActions) become unreachable variants"},
  {"id": "Q3", "desc": "Plan preserves existing behavior; no invented features, redesigns, or scope creep beyond the component's current responsibilities"},
  {"id": "Q4", "desc": "Verification is concrete: removed props surface as compile errors at call sites, a reorder test proves key correctness, and a kill-child test proves boundary isolation"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Split assessment", "## Refactor plan", "## Keys and lists", "## Error boundaries", "## Shared-library verdict"], "critical": true},
  {"type": "regex_count", "pattern": "variant:\\s*\"", "min": 2, "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "key=\\{\\w+\\.id\\}", "case_insensitive": false},
  {"type": "regex_count", "pattern": "ErrorBoundary", "min": 1, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Splits the file by JSX section size only; swaps six booleans for a six-field options object (same problem, new name); keeps `key={idx}` or "fixes" it by adding the array position to the key; wraps even more leaf buttons in boundaries; promotes `SummaryPanel` into `ui/` immediately because "duplication is bad".

## Repeatability notes

Fixed committed component; anchors quote literal strings from it; format checks are deterministic (section presence, variant-union sketches, key-by-id pattern, word count).
