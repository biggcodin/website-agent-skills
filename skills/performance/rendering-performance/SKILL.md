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
   `position: absolute` + spacer elements); for heavy rows consider
   virtualizing from ~50-100 rows. Keep total DOM nodes in the hundreds,
   not thousands. For plain content lists where JS virtualization is
   overkill, `content-visibility: auto` + `contain-intrinsic-size` defers
   off-screen layout/paint without a windowing library [rule from
   vercel-labs/agent-skills react-best-practices, MIT].
5. Reduce hydration cost: measure hydration duration in the trace, then
   apply, in order of leverage — ship less JS (asset-optimization), hydrate
   islands/partially (only interactive regions), defer hydration of
   below-fold widgets until idle or first interaction, move data fetching
   server-side so the client re-fetches less. In React, gate expensive
   derived renders with `useDeferredValue`/`useTransition` so typing stays
   responsive while the heavy render lags behind [methods from
   vercel-labs/agent-skills react-best-practices, MIT].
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
