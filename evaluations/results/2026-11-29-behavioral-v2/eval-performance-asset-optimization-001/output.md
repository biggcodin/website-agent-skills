# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:13:43Z_

---

## Asset inventory

| # | Asset | Category | Defect |
|---|-------|----------|--------|
| 1 | /img/hero-summer-sale.png | image | 4,201 KB PNG, LCP element with lazy loading, no srcset/sizes |
| 2 | /js/bundle.js | script | 1,912 KB with 1,467 KB unused JS, no route splitting |
| 3 | /img/gallery-1.jpg | image | 902 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 4 | /img/gallery-2.jpg | image | 688 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 5 | /img/gallery-3.jpg | image | 611 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 6 | /img/gallery-4.jpg | image | 540 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 7 | /img/gallery-5.jpg | image | 431 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 8 | /img/gallery-6.jpg | image | 238 KB JPEG, below fold, not lazy-loaded, no dimensions |
| 9 | fonts (11 woff files, 3 families) | font | 412 KB, no subsetting, no preload, display auto causing CLS |
| 10 | cdn.chatvendor.com/widgets/chat-widget.js | third-party | 180 KB, synchronous in <head>, render-blocking |
| 11 | /css/main.css | css | 92 KB render-blocking, 61% unused rules |
| 12 | /vendor/analytics.js | third-party | 45 KB synchronous in <head> |
| 13 | /img/icon-*.png (12 files) | image | 71 PNG icons, should be SVG |

## Image plan

### Hero image
- Format: AVIF with WebP fallback (photographic content)
- Target size: 250 KB (quality 75) from 4,201 KB
- Loading syntax:
  ```html
  <img class="hero-img"
       src="/img/hero-summer-sale-800.avif"
       srcset="/img/hero-summer-sale-480.avif 480w, /img/hero-summer-sale-800.avif 800w, /img/hero-summer-sale-1600.avif 1600w"
       sizes="(max-width: 600px) 480px, 800px"
       width="1600" height="900"
       alt="Summer sale — 40% off trail jackets"
       loading="eager" fetchpriority="high" decoding="async">
  ```
- Add preload in head for AVIF version

### Gallery images
- Format: WebP with JPEG fallback (photographic content)
- Target size: 150 KB each (quality 70-80)
- Loading syntax:
  ```html
  <img src="/img/gallery-1-800.webp"
       srcset="/img/gallery-1-480.webp 480w, /img/gallery-1-800.webp 800w"
       sizes="(max-width: 600px) 480px, 800px"
       width="800" height="600"
       alt="Trail jacket detail"
       loading="lazy" decoding="async">
  ```
- Apply to all 6 gallery images with appropriate dimensions

### Navigation icons
- Format: SVG sprite replacement
- Target size: ~1 KB total (from 71 KB)
- Implementation: Create SVG sprite with all 12 icons, use <use> elements
- Loading: inline SVG sprite, no lazy loading needed

## Font plan

- Families: Reduce to 2 families (Playfair Display for headings, Lato for body text)
- File count: 4 files total (2 families × 2 weights each)
- Subsetting: Subset to only required Unicode ranges for homepage content
- Preload: Primary Lato regular face for body text
- Display strategy:
  ```html
  <link rel="preload" href="/fonts/lato-regular-subset.woff2" as="font" type="font/woff2" crossorigin>
  <style>
    @font-face {
      font-family: 'Lato';
      src: url('/fonts/lato-regular-subset.woff2') format('woff2');
      font-display: swap;
      size-adjust: 1.02; /* metric-compatible fallback */
    }
  </style>
  ```
- CLS guard: size-adjust ensures text remains stable during font swap

## JS and CSS plan

### JavaScript
- Splitting: Implement route-level dynamic imports for /js/bundle.js
- Tree shaking: Add `"sideEffects": false` to package.json, replace moment.js with date-fns, replace lodash with lodash-es
- New initial budget: 170 KB (from 1,912 KB)
- Critical JS: Only homepage-specific code in initial bundle

### CSS
- Critical inline: Extract 14 KB of above-the-fold styles to inline <style>
- Defer: Load remaining CSS with media="print" onload="this.media='all'"
- Minify: Ensure CSS minification is enabled in build process
- Unused removal: Purge unused CSS classes using PurgeCSS

## Third-party audit

| Script | KB (gzip) | Blocking? | Decision |
|--------|-----------|-----------|----------|
| cdn.chatvendor.com/widgets/chat-widget.js | 180 | yes | Facade pattern, load on click, preconnect origin |
| /vendor/analytics.js | 45 | yes | Load async with preconnect, self-host if licensed |

## Re-measure plan

- Command: 
  ```bash
  npx lighthouse http://localhost:3000 --preset=perf --output=json --output-path=./post-optimization.json
  ```
- Byte deltas to confirm:
  - Images: From 8,453 KB to ~1,500 KB (82% reduction)
  - Scripts: From 2,137 KB to ~300 KB (86% reduction)
  - Fonts: From 412 KB to ~100 KB (76% reduction)
  - CSS: From 92 KB to ~50 KB (46% reduction)
- CLS target: ≤0.1 (current 0.14)
- Additional verification: Network panel check for LCP image high priority, non-blocking fonts, and no render-blocking third-party scripts
