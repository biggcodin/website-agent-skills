# Evaluation record: eval-frontend-component-architecture-001

- **Scenario**: Refactoring a boolean-explosion summary panel with drilled props, index keys, and misplaced error boundaries
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: frontend/component-architecture
- **Executed (UTC)**: 2026-11-29T20:03:26Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.79 = 0.6*anchor 0.83 + 0.2*format 0.80 + 0.2*quality 0.62)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] regex_count: count=0, expected [2,1000000000]
- [PASS] regex: key={item.id}
- [PASS] regex_count: count=2, expected [1,1000000000]
- [PASS] word_count_between: words=546, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | type OrderSummaryVariant = | { context: "detail-page"; highlight: boolean; showPromo: boolean; editable: boolean; actions: "show" | "hide" } |
| O2 | identified | 1.0 | Replace the footerText, footerIcon, and footerAlign trio with a footer slot: type Props = { // ... other props footer?: React.ReactNode; } |
| O3 (CRITICAL) | identified | 1.0 | This should be changed to use stable IDs: {props.order.lineItems.map((item) => ( <LineItemRow key={item.id} ... /> ))} |
| O4 | missed | 0.0 | no corresponding passage found |
| O5 | identified | 1.0 | Add ErrorBoundary around RecommendationWidget; Remove the current ErrorBoundary around just the delete button (too granular) |
| O6 | identified | 1.0 | Verdict: Do NOT extract to shared ui/ library yet. The "rule of two" is not met as WishlistSummaryPanel has only one consumer. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Proposed splits: 1. `OrderSummaryHeader` - Owns header state and rendering, receives order data and loading state |
| Q2 | partial | 0.5 | This reduces from 6 boolean props to a discriminated union with exactly 1 boolean per variant (highlight for detail page, compact for sidebar). |
| Q3 | identified | 1.0 | This fixes the drag-reorder bug where local edit state was incorrectly attached to rows after reordering. |
| Q4 | partial | 0.5 | With stable IDs, each row's state will correctly persist regardless of position changes. |

## Rationale

- CRITICAL format check(s) failed: count=0, expected [2,1000000000] -> status forced to Fail.
- Failed deterministic checks: regex_count (count=0, expected [2,1000000000])
- Anchors missed entirely: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
