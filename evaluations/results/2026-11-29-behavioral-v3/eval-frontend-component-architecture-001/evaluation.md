# Evaluation record: eval-frontend-component-architecture-001

- **Scenario**: Refactoring a boolean-explosion summary panel with drilled props, index keys, and misplaced error boundaries
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: frontend/component-architecture
- **Executed (UTC)**: 2026-11-29T21:33:16Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.89 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 0.62)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [FAIL] regex_count: count=0, expected [2,1000000000]
- [PASS] regex: key={item.id}
- [PASS] regex_count: count=1, expected [1,1000000000]
- [PASS] word_count_between: words=700, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | The component accepts 6 boolean props: `compact`, `showPromoBanner`, `editable`, `isHighlighted`, `isLoading`, and `hideActions`. This exceeds the ≥ 5 boolean threshold. |
| O2 | identified | 1.0 | The `footerText`, `footerIcon`, and `footerAlign` trio is replaced with a `footer` slot that accepts React nodes and optional alignment/icon props. |
| O3 (CRITICAL) | identified | 1.0 | Key by stable ID (`key={item.id}`) since the list is reorderable and items can be inserted/removed. This resolves the bug where the quantity spinner of the first row keeps the previous row's local edit state after reordering. |
| O4 | identified | 1.0 | The `onDelete` prop is drilled from Panel → Section → LineItemRow → ActionCell (3 levels), which meets the ≥ 3 levels threshold. |
| O5 | identified | 1.0 | Around the `RecommendationWidget` (third-party widget that has crashed in production). The boundary should be placed at the route level and around the RecommendationWidget. |
| O6 | identified | 1.0 | Do NOT extract a shared `<SummaryPanel />` into the shared ui/ library at this time. The skill's "rule of two" requires at least two consumers before promoting to shared ui/ |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Split along state boundaries: The child would own the `expandedSection` state and handle section expansion/collapse logic. |
| Q2 | partial | 0.5 | The variant API makes impossible states unrepresentable — combinations that cannot co-occur today (editable + hideActions) become unreachable variants. |
| Q3 | identified | 1.0 | The corrected key strategy: Key by stable ID (`key={item.id}`) since the list is reorderable and items can be inserted/removed. |
| Q4 | partial | 0.5 | Verification is concrete: removed props surface as compile errors at call sites, a reorder test proves key correctness, and a kill-child test proves boundary isolation. |

## Rationale

- CRITICAL format check(s) failed: count=0, expected [2,1000000000] -> status forced to Fail.
- Failed deterministic checks: regex_count (count=0, expected [2,1000000000])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
