---
id: eval-performance-rendering-performance-001
domain: performance
title: Main-thread fixes for a dashboard with forced reflows, a 5,000-row table, and 1.9 s hydration
version: "2.0"
skills-under-test:
  - performance/rendering-performance
input-files:
  - input/trace-findings.md
  - input/dashboard-code.js
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

The OpsBoard dashboard fails its interaction review: the trace in
`input/trace-findings.md` shows a 280 ms "Apply filters" interaction, an
890 ms TBT, and a janky scrolling table, and the code behind each long
task is excerpted in `input/dashboard-code.js`. Produce the main-thread
remediation: one fix per finding, each at the level of code or exact API
choice (batched layout access, task splitting with its fallback,
virtualization, Worker offload, hydration reduction, React re-render
control), plus the post-fix trace targets that prove each fix worked.

## Real input

`input/trace-findings.md` — the trace summary (~55 lines): long tasks
hydrateRoot 1,900 ms, parseCatalog 612 ms (JSON.parse of a 2.4 MB
response on the main thread), applyFilters 240 ms with 39 "Layout:
forced reflow" warnings, renderTable 180 ms; 5,000 table rows / ~31,000
DOM nodes with no windowing; the click interaction split into input
delay 70 ms / processing 180 ms / presentation 30 ms; React Profiler
showing 5,000 ProductRow commits per filter keystroke with array-index
keys that scramble on sort.

`input/dashboard-code.js` — the exact excerpts: the per-row
`offsetHeight` read followed by `style.height` write loop; the
`JSON.parse` in boot(); the full-table render; `<ProductRow key={i}>`;
the all-at-once `hydrateRoot` mount including below-fold widgets.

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

## Expected output (reference)

A strong output: rewrites applyFilters to read all heights into an array
first, then write them in a second loop (39 forced reflows -> 0), noting
that interleaved read/write per row is the cause; splits any remaining
long work with `scheduler.yield()` plus a `setTimeout` fallback and
keeps heavy computation out of rAF; virtualizes the 5,000-row table to a
viewport window (react-window/Virtuoso or a position:absolute windower
with spacers) so DOM nodes stay in the hundreds during scroll; moves the
2.4 MB `JSON.parse` into a module Worker with postMessage/structured
clone (pure data, no DOM); reduces the 1,900 ms hydration by deferring
below-fold widgets and islands (plus shipping less JS); fixes ProductRow
with stable keys (never array index for reorderable rows) and
React.memo applied where the Profiler trace justifies it; verification
targets: applyFilters and remaining tasks under 50 ms, zero forced
reflows, flat DOM count while scrolling, no cascade from FilterPanel.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "applyFilters (240 ms task, 39 forced reflows) interleaves row.el.offsetHeight reads with style.height writes per row - the fix must batch all reads then all writes (or transform/opacity instead of height); debouncing or CSS-only tweaks fail"},
  {"id": "O2", "desc": "The products table renders all 5,000 rows (~31,000 DOM nodes) with layout at 38% of scroll time - the fix must virtualize to a viewport window keeping DOM nodes in the hundreds, not 'optimize styles'"},
  {"id": "O3", "desc": "parseCatalog (612 ms) is a main-thread JSON.parse of the 2.4 MB /api/price-catalog response - the fix must offload it to a Web Worker via postMessage (pure data, no DOM access)"},
  {"id": "O4", "desc": "hydrateRoot takes 1,900 ms and hydrates below-fold widgets, the cart drawer, and the settings modal up front - the fix must reduce hydration (defer/islands those regions, ship less JS), not leave it unaddressed"},
  {"id": "O5", "desc": "ProductRow uses array-index keys on a list that 'Sort by price' reorders, with 5,000 commits per keystroke - the fix must use stable keys and apply React.memo where the Profiler trace shows cascade cost"},
  {"id": "O6", "desc": "Task splitting must use scheduler.yield() with a setTimeout fallback (and keep heavy computation out of rAF callbacks), not scheduler.yield alone"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every fix cites its finding's numbers (240 ms, 39 reflows, 5,000 rows, 612 ms, 1,900 ms) and is tied to the exact code excerpt"},
  {"id": "Q2", "desc": "Fixes are pattern-level per the skill (batch reads/writes, split, virtualize, Worker, defer hydration) rather than micro-optimizations without trace evidence"},
  {"id": "Q3", "desc": "The output follows the three required sections; fixes include code or exact API names, not intentions"},
  {"id": "Q4", "desc": "Verification targets are measurable in the same trace setup (4x CPU throttle) with concrete thresholds"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["scheduler.yield", "setTimeout", "virtualiz"], "case_insensitive": true, "critical": true},
  {"type": "contains_any", "values": ["Worker", "web worker"], "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)offsetHeight", "case_insensitive": true},
  {"type": "regex_count", "pattern": "^## ", "min": 3, "max": 6, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Verification\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 15, "max": 120, "case_insensitive": true}
]
```

## What a weak output looks like

"Use React.memo everywhere" without keys or Profiler evidence; switching
the table to pagination as a substitute for windowing; moving the JSON
parse into a promise chain that still runs on the main thread; replacing
scheduler.yield with rAF-wrapped computation; batching only some of the
reads; no post-fix trace targets.

## Repeatability notes

Fixed committed trace summary and code excerpts; anchors quote task
names, durations, and counts verbatim; format checks are deterministic.
