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
   `width`/`height` (or CSS `aspect-ratio`) so no CLS. Preload exactly one
   LCP candidate in the head when discovery is late — never preload several
   possible LCP images, that wastes the bandwidth the real LCP needs
   [caution re-expressed from vercel-labs image-LCP guidance, methods only].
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
| Icon/component barrel package (lucide-react, MUI, react-icons) | Deep imports or bundler `optimizePackageImports` — a barrel entry point can add hundreds of ms to import cost; tree-shaking cannot fix the barrel itself [rule from vercel-labs/agent-skills react-best-practices, MIT] |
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
