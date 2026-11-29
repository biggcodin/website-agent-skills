# Performance trace summary — OpsBoard admin dashboard (build 2026.45)

Recorder: Chrome DevTools Performance panel, mid-tier mobile profile
(4x CPU slowdown), one trace covering load plus a single "Apply
filters" click. Node counts from the Elements panel; reflow warnings
from the Performance log ("Layout: forced reflow").

## Long tasks (> 50 ms)

| Task         | Duration | What it contains |
|--------------|----------|------------------|
| hydrateRoot  | 1,900 ms | hydration of the entire dashboard tree at load |
| parseCatalog | 612 ms   | JSON.parse of /api/price-catalog (2.4 MB response), executed on the main thread at startup |
| applyFilters | 240 ms   | "Apply filters" click handler; the log recorded 39 "Layout: forced reflow" warnings inside this one task |
| renderTable  | 180 ms   | renders all 5,000 rows of the products table into the DOM |

Total blocking time (TBT) over the trace: 890 ms.

## DOM and layout

- The products table renders all 5,000 rows at once: ~31,000 DOM nodes.
- Scroll sampling: style/recalc + layout account for 38% of main-thread
  time; the node count keeps growing during scroll (no windowing).
- The applyFilters excerpt (dashboard-code.js) shows the classic
  read/write/read/write interleaving: offsetHeight read -> style.height
  write, per row, across 40 visible cards. Each write invalidates
  layout, so every subsequent read forces a reflow — 39 in one click.

## Interaction detail — "Apply filters" click

| Phase              | Time   |
|--------------------|--------|
| Input delay        | 70 ms  |
| Processing time    | 180 ms |
| Presentation delay | 30 ms  |
| Total              | 280 ms (INP budget: 200 ms) |

## React Profiler

- Any state change in FilterPanel re-renders all 5,000 ProductRow
  children (one commit storm per keystroke in the filter input).
- ProductRow instances are keyed by array index; "Sort by price"
  reorders the rows array, so index keys scramble row state after
  sorting (a correctness bug as well as a perf smell).
- No React.memo on ProductRow; each row re-runs its formatting
  function on every parent render. The Profiler trace confirms the
  cascade: 5,000 commits per filter keystroke.

## Environment notes

- The price catalog endpoint returns 2.4 MB of JSON and cannot be
  reduced server-side this quarter.
- Hydration was measured on the throttled profile; the dashboard ships
  its full JS bundle up front (no islands, no deferred hydration).
