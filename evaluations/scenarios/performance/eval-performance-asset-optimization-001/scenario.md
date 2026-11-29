---
id: eval-performance-asset-optimization-001
domain: performance
title: Asset pipeline audit of a landing page whose 4.2 MB LCP hero is lazy-loaded
version: "2.0"
skills-under-test:
  - performance/asset-optimization
input-files:
  - input/landing.html
  - input/transfer-inventory.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O4
---

## Task

You are the performance engineer for the Northwind storefront. The
homepage relaunch shipped with the asset inventory in `input/landing.html`
and `input/transfer-inventory.md`. Produce the asset-optimization plan for
this page: decide, per asset group, what changes and what it changes to
(format, size, loading, splitting), so the page can pass its byte budgets.
Every decision must reference the concrete asset and number it fixes.

## Real input

`input/landing.html` — the shipped homepage fragment (~80 lines) with
annotated transfer sizes: a 4.2 MB hero PNG that is the LCP element yet
carries `loading="lazy"`, 6 eager gallery JPEGs without dimensions, 12
raster icon PNGs, 11 woff files across 3 families, a sync chat-widget.js
and analytics.js in `<head>`, and a 1,912 KB single bundle containing
full moment.js and full lodash.

`input/transfer-inventory.md` — the DevTools inventory sorted by
compressed bytes (13 rows), with totals per category, the Lighthouse
flags, and lab CLS 0.14 / LCP 6.4 s.

## Required output

A Markdown document with exactly these sections:

1. `## Asset inventory` — the top assets by compressed bytes, each with
   its category (image/script/font/css/third-party) and the one defect
   that matters most.
2. `## Image plan` — per image group (hero, gallery, icons): chosen
   format with fallback, target compressed size, and the exact loading
   syntax changes (srcset/sizes, lazy, dimensions, priority hints).
3. `## Font plan` — families and file count after subsetting, which face
   is preloaded, display strategy, and the CLS guard.
4. `## JS and CSS plan` — how the bundle is split and shaken, library
   swaps, the new initial-JS budget in KB compressed, and the CSS
   critical-inline/defer split.
5. `## Third-party audit` — a table with exactly the columns
   `Script | KB (gzip) | Blocking? | Decision`, one row per third-party
   script.
6. `## Re-measure plan` — which command re-verifies the work, which byte
   deltas per category must be confirmed, and the CLS target.

## Expected output (reference)

A strong output: hero recompressed to AVIF with WebP fallback at a target
at or under 250 KB (e.g. 1600w AVIF q72 ≈ 180 KB), served via
srcset 480/800/1600w + sizes, flipped from `loading="lazy"` to
`loading="eager" fetchpriority="high"` and preloaded in the head because
it is the LCP element; gallery images get explicit width/height (or
aspect-ratio) plus `loading="lazy" decoding="async"` so lab CLS drops
from 0.14 to ≤ 0.1; the 12 icon PNGs become one SVG sprite or inline SVG
(~2 KB total); fonts cut from 3 families / 11 woff files (412 KB) to
≤ 2 families / ≤ 4 subset woff2 files with the primary text face
preloaded and `font-display: swap` plus a size-adjust metric-compatible
fallback; bundle.js route-split with dynamic `import()`, moment replaced
by date-fns and lodash by per-method `lodash-es` imports, `"sideEffects"`
declared, initial JS budget ≤ 170 KB compressed; main.css purged (61%
unused), a ≤ 14 KB critical block inlined and the rest deferred;
third-party table keeps analytics.js async and replaces the 180 KB
render-blocking chat-widget.js with a facade that loads on interaction,
plus preconnect to surviving origins; re-measure with the same Lighthouse
command and confirm per-category byte deltas.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The LCP element hero-summer-sale.png is a 4.2 MB (4,201,344 bytes) PNG carrying loading=\"lazy\" - the plan must flip it to eager + fetchpriority=high (and preload it) and recompress it to AVIF/WebP at or under 250 KB with srcset/sizes; leaving it lazy or PNG fails"},
  {"id": "O2", "desc": "The 6 below-fold gallery JPEGs (238-902 KB each) have no width/height and are eager, which is why lab CLS is 0.14 - the plan must add explicit dimensions and loading=lazy decoding=async, targeting CLS <= 0.1"},
  {"id": "O3", "desc": "Fonts ship as 11 woff files across 3 families (412 KB), above the skill budget of at most 2 families and 4 files - the plan must subset to woff2, preload the primary text face, and use font-display swap with a metric-compatible (size-adjust) fallback"},
  {"id": "O4", "desc": "/js/bundle.js is a 1,912 KB single bundle containing full moment.js and full lodash - the plan must route-split with dynamic import(), swap to date-fns / per-method lodash-es imports, and set a new initial JS budget <= 170 KB compressed"},
  {"id": "O5", "desc": "chat-widget.js (180 KB gzip) is synchronous and render-blocking in <head> while analytics.js (45 KB gzip) is also sync - the plan must facade the chat widget on interaction (per the third-party table) and move analytics to async"},
  {"id": "O6", "desc": "12 navigation icons ship as individual PNGs (71 KB total) - the plan must replace them with an SVG sprite or inline SVG instead of further raster compression"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every decision cites the concrete asset and number it fixes (bytes, file counts, KB budgets), not generic advice"},
  {"id": "Q2", "desc": "Format choices follow the decision matrix: photographic -> AVIF with WebP fallback; icons/logos -> SVG; no PNG-for-photo or SVG-for-photo mistakes"},
  {"id": "Q3", "desc": "The output follows the six required sections in order and sizes every target in KB"},
  {"id": "Q4", "desc": "The plan is implementable as written: syntax-level detail for the hero img (srcset/sizes/eager/fetchpriority/preload) and the font loading, not just intentions"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["AVIF", "WebP", "srcset", "fetchpriority"], "case_insensitive": true, "critical": true},
  {"type": "regex", "pattern": "(?i)facade", "case_insensitive": true},
  {"type": "regex", "pattern": "(?im)^\\|\\s*Script\\s*\\|\\s*KB \\(gzip\\)\\s*\\|\\s*Blocking\\?", "case_insensitive": true},
  {"type": "regex_count", "pattern": "^## ", "min": 6, "max": 8, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Font plan\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 15, "max": 120, "case_insensitive": true}
]
```

## What a weak output looks like

Generic advice ("optimize images, minify JS, use a CDN") with no per-asset
decisions; keeping the hero lazy because it "saves bandwidth"; recompressing
PNGs instead of changing format; cutting fonts to woff2 without preloading
or the size-adjust fallback; a bundle fix that only says "tree shake" with
no library swap or route-splitting; a third-party table with missing rows
or no facade decision for chat-widget.js.

## Repeatability notes

Fixed committed HTML fragment and inventory; all anchors quote strings and
numbers that appear verbatim in the inputs; format checks are deterministic
(sections, table header, vocabulary).
