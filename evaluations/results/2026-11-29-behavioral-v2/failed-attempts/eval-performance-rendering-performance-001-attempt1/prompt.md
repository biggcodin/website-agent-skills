# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: performance/rendering-performance
```markdown
---
name: rendering-performance
description: >-
  Improves runtime rendering performance: main-thread long-task analysis,
  task splitting with requestAnimationFrame and scheduler.yield, hydration
  cost reduction, list virtualization, batched layout reads and writes to
  stop layout thrashing, Web Worker offloading, and React re-render
  control. Use when interactions stutter, scrolling janks, or the main
  thread is saturated after load.
license: MIT
metadata:
  domain: performance
  version: "1.0.0"
  author: website-agent-skills
  tags: main-thread, hydration, virtualization, layout-thrashing, workers, react
  related: core-web-vitals, web-performance-analysis, asset-optimization
---

# Rendering Performance

Makes the page stay smooth after it has loaded: keep main-thread tasks under
~50 ms so interactions stay inside the INP budget, stop forced reflows, cut
hydration cost, and render only what is on screen. Load-time work lives in
asset-optimization; metric-level triage lives in core-web-vitals.

## When to use

- Clicks/typing feel laggy; DevTools shows long tasks or a saturated main
  thread (INP symptoms).
- Scrolling janks on long lists; big DOM causes slow style/layout.
- Hydration blocks the page; initial JS executes for seconds.
- React app re-renders excessively (Profiler shows cascade storms).

## When not to use

- Slow network or heavy assets: asset-optimization.
- Unclear which metric or phase regressed: web-performance-analysis first.
- Server response time: caching-strategies / backend profiling.

## Prerequisites

- Chrome DevTools Performance panel; React DevTools Profiler for React apps.
- The running app and a repeatable interaction that shows the jank.
- The shared INP threshold (<= 200 ms good) as the target.

## Procedure

1. Measure first: record a Performance trace while repeating the slow
   interaction. Note tasks > 50 ms, their bottom-up cost, and forced
   reflow warnings ("Layout: forced reflow" in the log). Without this you
   are optimizing vibes.
2. Split long tasks so the browser can handle input between chunks:

   ```js
   async function processQueue(items) {
     for (const item of items) {
       doWork(item);                                  // < 50 ms of work
       if ('scheduler' in window && 'yield' in scheduler) {
         await scheduler.yield();                     // prioritize input
       } else {
         await new Promise((r) => setTimeout(r, 0));  // fallback
       }
     }
   }
   ```

   Reserve `requestAnimationFrame` for visual writes; never queue heavy
   computation inside rAF callbacks.
3. Stop layout thrashing — batch reads, then writes:

   ```js
   // Bad: interleaved read/write forces a reflow per card
   for (const card of cards) card.style.height = card.offsetHeight + 'px';

   // Good: read all, then write all
   const heights = cards.map((c) => c.offsetHeight);
   cards.forEach((c, i) => { c.style.height = heights[i] + 'px'; });
   ```

   Prefer `transform`/`opacity` for animations (compositor-only, no layout).
4. Virtualize long lists: beyond ~500 rendered rows, render only the
   viewport window (react-window, Virtuoso, or a custom windower with
   `position: absolute` + spacer elements). Keep total DOM nodes in the
   hundreds, not thousands.
5. Reduce hydration cost: measure hydration duration in the trace, then
   apply, in order of leverage — ship less JS (asset-optimization), hydrate
   islands/partially (only interactive regions), defer hydration of
   below-fold widgets until idle or first interaction, move data fetching
   server-side so the client re-fetches less.
6. Offload pure computation to a Web Worker (no DOM access):

   ```js
   const worker = new Worker(new URL('./parse.worker.js', import.meta.url),
     { type: 'module' });
   worker.postMessage(bigPayload);        // JSON > ~1 MB, search, math
   worker.onmessage = (e) => render(e.data);
   ```

   Candidates: JSON parsing, sorting large datasets, image/canvas pixel
   work. Copy structured-cloneable data only; never hand a Worker the DOM.
7. React re-render control (measure with the Profiler first — memo is not
   free): stable list keys (never array index for reorderable lists),
   `React.memo` on expensive pure components, `useCallback`/`useMemo` only
   where a Profiler trace shows cascade cost, colocate state to the
   smallest subtree that needs it, and derive state instead of syncing it.

## Decision guidance

| Situation | Action |
|-----------|--------|
| One task 150-300 ms on click | Split inside the handler (step 2) |
| Handler reads then writes layout repeatedly | Batch reads/writes (step 3) |
| 5,000-row table | Virtualize (step 4) |
| Hydration > 1 s on mobile | Islands/deferred hydration + JS diet (step 5) |
| Heavy JSON parse at startup | Move to Worker (step 6) |
| Typing lags in controlled input | Debounce expensive effects; memo the subtree |
| Scroll jank, no long tasks | Check compositor: avoid layout-triggering animations |

## Verification

- Post-fix trace: tasks in the fixed path < 50 ms (or fewer of them); INP
  proxy (TBT) improved in `npx lighthouse http://localhost:3000 --preset=perf`.
- No forced-reflow warnings for the fixed interaction.
- DOM node count during scroll stays flat (virtualization working).
- React Profiler: the targeted subtree no longer re-renders on unrelated
  state changes.

## Failure handling

- Worker cannot be used (needs DOM): restructure into pure functions over
  plain data, or move the work server-side.
- `scheduler.yield` unsupported: keep the fallback chain (step 2) and note
  the browser gap in the PR.
- Virtualization breaks measurements (fixed rows required): switch to
  variable-size support in the chosen library rather than fighting it.

## Limitations

- Trace results vary by device profile — record on throttled mid-tier CPU.
- Framework advice here is pattern-level; check the current docs for
  framework-specific APIs (Suspense, useSyncExternalStore, etc.).
- Micro-optimizations without a trace are negative value; re-measure after
  every change — the profiler is the judge, not intuition.

## Completion criteria

- [ ] Before/after traces archived showing task reduction on the target path.
- [ ] Long tasks split or moved off the main thread; fallbacks in place.
- [ ] Layout reads/writes batched; no forced reflows in the interaction path.
- [ ] Long lists virtualized; DOM count bounded while scrolling.
- [ ] Hydration reduced (islands/defer) or explicitly ruled out with numbers.
- [ ] React re-render fixes validated in the Profiler, not assumed.

## References

- ../../../references/core-web-vitals-thresholds.md — INP gate and long-task causes.
- ../../../standards/engineering-standards.md — profiling artifact conventions.

```

## Task
The OpsBoard dashboard fails its interaction review: the trace in
`input/trace-findings.md` shows a 280 ms "Apply filters" interaction, an
890 ms TBT, and a janky scrolling table, and the code behind each long
task is excerpted in `input/dashboard-code.js`. Produce the main-thread
remediation: one fix per finding, each at the level of code or exact API
choice (batched layout access, task splitting with its fallback,
virtualization, Worker offload, hydration reduction, React re-render
control), plus the post-fix trace targets that prove each fix worked.

## Input

### File: input/trace-findings.md
```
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

```

### File: input/dashboard-code.js
```
// dashboard-code.js — excerpts from OpsBoard build 2026.45
// These are the exact code paths behind the long tasks in
// trace-findings.md.

// 1) "Apply filters" click handler (240 ms task, 39 forced reflows)
function applyFilters(rows) {
  const target = document.querySelector('.table-body');
  for (const row of rows) {
    // read then write, per row — forces a reflow on every iteration
    row.el.style.height = row.el.offsetHeight + 'px';
    row.el.classList.toggle('dim', !row.matchesFilter);
  }
  target.scrollTop = 0;
}

// 2) Startup: the 2.4 MB price catalog parsed on the main thread
async function boot() {
  const res = await fetch('/api/price-catalog');
  const catalog = JSON.parse(await res.text()); // 612 ms task
  renderTable(catalog);
}

// 3) Table: every row rendered, no windowing (5,000 rows, ~31,000 nodes)
function renderTable(catalog) {
  const body = document.querySelector('.table-body');
  body.innerHTML = '';
  for (const row of catalog.rows) {
    body.appendChild(buildRowEl(row));
  }
}

// 4) React region: index keys on a reorderable list, no memo
function ProductTable({ rows }) {
  return (
    <div className="table-body">
      {rows.map((row, i) => (
        // index key; "Sort by price" reorders `rows`
        <ProductRow key={i} row={row} />
      ))}
    </div>
  );
}

// 5) App shell: everything hydrates up front at load
function mountDashboard() {
  hydrateRoot(document.getElementById('root'), <Dashboard />);
  // Dashboard includes the below-fold report widgets, the cart drawer,
  // and the settings modal — none interactive during first paint.
}

```

## Required output
A Markdown document with exactly these sections:

1. `## Trace findings` — every task over 50 ms with its duration and
   driver, the forced-reflow count, and the DOM node count.
2. `## Fixes` — one numbered fix per finding with code or the exact API
   choice: (a) batched reads/writes for applyFilters; (b) task splitting
   for any remaining long work, with the fallback when scheduler.yield
   is unavailable; (c) virtualization for the 5,000-row table; (d) the
   Worker offload for the catalog parse; (e) the hydration reduction;
   (f) the React key/memo fixes.
3. `## Verification` — what the post-fix trace must show: task
   durations, forced-reflow count, DOM node count during scroll, and
   the Profiler result.

