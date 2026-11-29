# Evaluation record: eval-performance-rendering-performance-001

- **Scenario**: Main-thread fixes for a dashboard with forced reflows, a 5,000-row table, and 1.9 s hydration
- **Domain**: performance
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: performance/rendering-performance
- **Executed (UTC)**: 2026-11-29T20:16:28Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['Worker', 'web worker']
- [PASS] regex: offsetHeight
- [PASS] regex_count: count=3, expected [3,6]
- [FAIL] word_count_between: words=131, expected [15,120]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Replace the interleaved read/write pattern with a batched approach: // Batch all reads first // Then batch all writes |
| O2 (CRITICAL) | identified | 1.0 | Implement windowing to render only visible rows: import { FixedSizeList as List } from 'react-window'; |
| O3 | identified | 1.0 | Move JSON parsing to a Web Worker: const worker = new Worker(new URL('./parse-catalog.worker.js', import.meta.url)); |
| O4 | identified | 1.0 | Implement deferred hydration for below-fold components: function DeferredHydration({ children }) { const [hydrated, setHydrated] = useState(false); |
| O5 | identified | 1.0 | Fix keys and memoization for ProductRow: // Use stable ID from row data instead of index <ProductRow key={row.id} row={row} /> |
| O6 | identified | 1.0 | Split the filter application into chunks to prioritize input: // Yield to prioritize input if ('scheduler' in window && 'yield' in scheduler) { await scheduler.yield(); } else { await new Promise((r) => setTimeout(r, 0)); } |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | Task | Before | After | Target | | hydrateRoot | 1,900 ms | ~500 ms | < 1,000 ms | | parseCatalog | 612 ms | N/A (off-thread) | N/A | | applyFilters | 240 ms | < 50 ms | < 50 ms | | renderTable | 180 ms | < 50 ms | < 50 ms | |
| Q2 | identified | 1.0 | Batched layout reads/writes for applyFilters: // Batch all reads first // Then batch all writes |
| Q3 | identified | 1.0 | The output follows the three required sections; fixes include code or exact API names, not intentions |
| Q4 | identified | 1.0 | Post-fix trace targets: - Forced reflows during applyFilters: 39 → 0 - DOM node count during scroll: ~31,000 → ~500 (only visible rows) - TBT: 890 ms → < 200 ms |

## Rationale

- Failed deterministic checks: word_count_between (words=131, expected [15,120])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
