# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: performance/asset-optimization
```markdown
---
name: asset-optimization
description: >-
  Runs the asset pipeline audit: converts images to modern formats with
  compression targets and responsive srcset/sizes, lazy loads below-fold
  media with reserved dimensions, preloads and subsets fonts, minifies
  CSS and JS with code splitting and tree shaking, and audits third-party
  scripts. Use when bundles are heavy, images dominate the waterfall, or
  page weight budgets fail.
license: MIT
metadata:
  domain: performance
  version: "1.0.0"
  author: website-agent-skills
  tags: images, fonts, minification, code-splitting, tree-shaking, third-party
  related: core-web-vitals, web-performance-analysis, caching-strategies
---

# Asset Optimization

Shrinks what the network carries: right-format images at the right size,
fonts that do not block rendering, JS split and shaken to the used parts,
CSS dead-code-free, and third-party scripts held on a leash. Format
selection and responsive syntax details live in references/image-format-guide.md
(same folder); thresholds come from the shared vitals reference.

## When to use

- The waterfall shows images or JS dominating transferred bytes.
- Lighthouse flags "serve images in modern formats", "unused JavaScript",
  or "properly size images".
- A performance budget from web-performance-analysis is exceeded.
- Adding fonts, a new SDK, or a video/hero to a page.

## When not to use

- Diagnosing which metric regressed: web-performance-analysis.
- Server/edge response time: caching-strategies.
- Runtime main-thread work after assets arrive: rendering-performance.

## Prerequisites

- Node 18+; the build config (webpack/Vite/etc.); image source files.
- An inventory of transfers: Lighthouse `--preset=perf` JSON or DevTools
  Network HAR export.
- The format guide (references/image-format-guide.md) and thresholds ref.

## Procedure

1. Inventory: list the top 10 assets by compressed bytes and their
   priorities:

   ```bash
   npx lighthouse http://localhost:3000 --preset=perf --output=json \
     --output-path=./perf.json --chrome-flags="--headless=new"
   npx webpack-bundle-analyzer ./stats.json   # or vite-bundle-visualizer
   ```

2. Images — pick format with the decision matrix (image-format-guide.md):
   photographic content -> AVIF with WebP fallback, then JPEG; icons/logos ->
   SVG; pixel-faithful screenshots -> PNG or lossless WebP. Compression
   targets: photos <= 150-200 KB (quality 70-80), hero <= 250 KB.
3. Make images responsive with `srcset`/`sizes` and never lazy-load the LCP:

   ```html
   <img
     src="hero-800.avif"
     srcset="hero-480.avif 480w, hero-800.avif 800w, hero-1600.avif 1600w"
     sizes="(max-width: 600px) 480px, 800px"
     width="1600" height="900"
     alt="Team at the annual offsite"
     loading="eager" fetchpriority="high" decoding="async">
   ```

   Below-fold media: `loading="lazy" decoding="async"` + explicit
   `width`/`height` (or CSS `aspect-ratio`) so no CLS. Preload the LCP image
   in the head when discovery is late.
4. Fonts: at most 2 families and 4 files; `woff2` only, subset via
   `unicode-range`; preload the primary text face; use `font-display: swap`
   with a metric-compatible fallback (`size-adjust`) to keep CLS <= 0.1.

   ```html
   <link rel="preload" href="/fonts/inter-var-subset.woff2" as="font"
         type="font/woff2" crossorigin>
   ```

5. JS: split routes/components with dynamic `import()` so the initial
   bundle holds only the current route; ensure tree shaking via
   `"sideEffects": false` (or explicit list) in package.json; keep
   minification on (terser/esbuild default in modern bundlers); budget
   initial JS <= 170 KB compressed.
6. CSS: minify, purge unused classes, inline the critical block (aim
   <= 14 KB so it fits the initial congestion window), defer the rest.
7. Third-party audit: for each script record owner, KB compressed, blocking
   behavior, and whether it may be cut. Table format:

   | Script | KB (gzip) | Blocking? | Decision |
   |--------|-----------|-----------|----------|
   | analytics.js | 45 | no | keep, load async |
   | chat-widget.js | 180 | yes | facade on interaction |

   Replace heavyweight embeds with facade buttons that load the real embed
   on click; self-host fonts/analytics where licensing allows; add
   `preconnect` to the origins that genuinely survive the audit.
8. Re-measure with the same Lighthouse command; confirm byte deltas per
   category (script/image/font) and CLS held <= 0.1.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Image is the LCP element | Eager + fetchpriority + preload; never lazy |
| Hero photo > 250 KB | Recompress AVIF/WebP at lower quality first, then resize |
| Many small icons | SVG sprite or icon font -> inline SVG; not PNGs |
| Bundle > 170 KB | Route-split, then inspect duplicate deps in analyzer |
| Giant utility library (moment, lodash full) | Swap to date-fns/lodash-es per-method imports |
| Required but slow third party | Facade + preconnect + async; revisit yearly |

## Verification

- Same-command Lighthouse run: script/image/font byte budgets respected;
  "unused JavaScript" and "modern formats" audits pass.
- CLS lab value <= 0.1 with lazy images in place (dimensions reserved).
- Network panel: fonts non-blocking; no third-party script on the critical
  path; LCP image High priority.
- Waterfall re-check: total transfer reduced; nothing below-fold preloaded
  wastefully (audit preloads after adding them).

## Failure handling

- AVIF encoding too slow for the CMS pipeline: encode WebP by default, AVIF
  for top pages; serve fallback via `<picture>` (see format guide).
- Tree shaking ineffective on a vendor lib: check its ESM builds and
  `sideEffects` flag; pin an ESM-compatible version or replace the lib.
- Third-party team refuses slimming: isolate in an iframe/lazy tag, budget
  it explicitly, and re-audit next quarter.

## Limitations

- Cannot fully fix hostile third-party payload; containment is the goal.
- Format guidance decays (support matrix moves); verify at caniuse before
  cutting fallbacks.
- Image CDNs vary in capabilities (on-the-fly AVIF, DPR-aware srcset);
  feature-check before assuming.

## Completion criteria

- [ ] Asset inventory recorded with before/after bytes per category.
- [ ] Images: modern formats, correct sizes, srcset/sizes, lazy + dimensions
      below fold, LCP image eager/high priority.
- [ ] Fonts: <= 2 families, subset woff2, preloaded primary, swap + fallback.
- [ ] JS: route-split, tree-shaken, minified, initial budget met.
- [ ] CSS: minified/purged, critical inline, rest deferred.
- [ ] Third-party table produced; facades/cuts applied; re-measure done.

## References

- references/image-format-guide.md — format matrix, srcset syntax, fonts.
- ../../../references/core-web-vitals-thresholds.md — budgets and hints map.

```

## Task
You are the performance engineer for the Northwind storefront. The
homepage relaunch shipped with the asset inventory in `input/landing.html`
and `input/transfer-inventory.md`. Produce the asset-optimization plan for
this page: decide, per asset group, what changes and what it changes to
(format, size, loading, splitting), so the page can pass its byte budgets.
Every decision must reference the concrete asset and number it fixes.

## Input

### File: input/landing.html
```
<!DOCTYPE html>
<!-- Homepage template — Northwind Outfitters summer sale relaunch,
     shipped to production 2026-11-18 as build 2026.11.18-r3.
     The comments record production transfer sizes measured in DevTools
     (gzip) so the audit can be done from this fragment alone. -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Northwind Outfitters — Summer Sale</title>

  <!-- 92 KB gzip, single file, render-blocking.
       Coverage tab: 61% of its rules are unused on this route. -->
  <link rel="stylesheet" href="/css/main.css">

  <!-- 45 KB gzip, executed synchronously in <head> -->
  <script src="/vendor/analytics.js"></script>

  <!-- 180 KB gzip, synchronous, render-blocking on 4G -->
  <script src="https://cdn.chatvendor.com/widgets/chat-widget.js"></script>

  <!-- 11 woff files across 3 families (Playfair Display, Lato,
       Montserrat), 412 KB total, none subset, no preload,
       font-display defaults to auto (invisible text while loading) -->
  <link rel="stylesheet" href="/fonts/playfair.css">
  <link rel="stylesheet" href="/fonts/lato.css">
  <link rel="stylesheet" href="/fonts/montserrat.css">
</head>
<body>
  <header class="site-nav">
    <!-- 12 navigation icons shipped as individual PNGs, ~6 KB each -->
    <img src="/img/icon-cart.png" alt="Cart">
    <img src="/img/icon-search.png" alt="Search">
    <img src="/img/icon-account.png" alt="Account">
    <img src="/img/icon-deals.png" alt="Deals">
    <img src="/img/icon-stores.png" alt="Stores">
    <img src="/img/icon-support.png" alt="Support">
    <img src="/img/icon-returns.png" alt="Returns">
    <img src="/img/icon-gift.png" alt="Gift cards">
    <img src="/img/icon-truck.png" alt="Shipping">
    <img src="/img/icon-flag.png" alt="Region">
    <img src="/img/icon-star.png" alt="Wishlist">
    <img src="/img/icon-menu.png" alt="Menu">
  </header>

  <!-- LCP element. 3840x2160 PNG, 4.2 MB (4,201,344 bytes) on the wire,
       displayed at 1440 CSS px wide. No width/height, no srcset, and it
       is lazy-loaded even though it sits above the fold. -->
  <section class="hero">
    <img class="hero-img"
         src="/img/hero-summer-sale.png"
         alt="Summer sale — 40% off trail jackets"
         loading="lazy" decoding="async">
    <a class="cta" href="/sale">Shop the sale</a>
  </section>

  <!-- Below-fold gallery: 6 photos, 480-900 KB each as JPEG,
       no width/height attributes, not lazy-loaded -->
  <section class="gallery">
    <img src="/img/gallery-1.jpg" alt="Trail jacket detail">
    <img src="/img/gallery-2.jpg" alt="Hiker at sunrise">
    <img src="/img/gallery-3.jpg" alt="Campsite overview">
    <img src="/img/gallery-4.jpg" alt="Boots on granite">
    <img src="/img/gallery-5.jpg" alt="Packing list flat-lay">
    <img src="/img/gallery-6.jpg" alt="Rain shell in wind">
  </section>

  <footer>
    <p>© 2026 Northwind Outfitters</p>
  </footer>

  <!-- Initial bundle: 1.9 MB (1,912 KB gzip) single file shared by every
       route. Contains full moment.js (all locales) and full lodash.
       No dynamic import(); no route-level splitting. -->
  <script src="/js/bundle.js"></script>
</body>
</html>

```

### File: input/transfer-inventory.md
```
# Homepage transfer inventory — cold load, DevTools Network panel

Captured: 2026-11-24, build 2026.11.18-r3, Fast 3G/4G mix, mobile profile.
Sorted by compressed bytes on the wire. Priorities as shown in the
Network panel Priority column.

| # | Asset | Category | Compressed (KB) | Priority | Notes |
|---|-------|----------|-----------------|----------|-------|
| 1 | /img/hero-summer-sale.png | image | 4,201 | Low | PNG 3840x2160 rendered at 1440 CSS px; this is the LCP element yet carries `loading="lazy"` |
| 2 | /js/bundle.js | script | 1,912 | Medium | one bundle for all routes; full moment.js (all locales) + full lodash inside |
| 3 | /img/gallery-1.jpg | image | 902 | Low | below fold, eager, no dimensions |
| 4 | /img/gallery-2.jpg | image | 688 | Low | below fold, eager, no dimensions |
| 5 | /img/gallery-3.jpg | image | 611 | Low | below fold, eager, no dimensions |
| 6 | /img/gallery-4.jpg | image | 540 | Low | below fold, eager, no dimensions |
| 7 | /img/gallery-5.jpg | image | 431 | Low | below fold, eager, no dimensions |
| 8 | /img/gallery-6.jpg | image | 238 | Low | below fold, eager, no dimensions |
| 9 | fonts (11 woff files, 3 families) | font | 412 | High | full unicode ranges, no subsetting, no preload, display auto |
| 10 | cdn.chatvendor.com/widgets/chat-widget.js | third-party | 180 | High | synchronous in `<head>`, render-blocking |
| 11 | /css/main.css | css | 92 | High | render-blocking; 61% of rules unused on this route |
| 12 | /vendor/analytics.js | third-party | 45 | High | synchronous in `<head>` |
| 13 | /img/icon-*.png (12 files) | image | 71 | Low | nav icons as raster PNGs, ~6 KB each |

Totals: 10,323 KB transferred; images 8,453 KB; scripts 2,137 KB;
fonts 412 KB; css 92 KB.

Lighthouse (mobile, median of 3) flags:
- "Serve images in modern formats" — 4 audits failed
- "Properly size images" — hero 2.7x larger than displayed
- "Unused JavaScript" — 1,467 KB of bundle.js unused on this route
- "Offscreen images" — gallery not deferred
- "Eliminate render-blocking resources" — main.css, analytics.js, chat-widget.js

Lab CLS: 0.14 — gallery images push the footer down as they decode
(no width/height reserved). LCP: 6.4 s lab median, element = hero PNG.

```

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

