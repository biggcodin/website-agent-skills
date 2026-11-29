# Image Format and Font Loading Guide

Companion reference for asset-optimization. Values are current practice;
verify browser support at caniuse before cutting fallbacks.

---

## 1. Format decision matrix

| Format | Best for | vs JPEG size | Alpha | Animation | Support | Notes |
|--------|----------|-------------|-------|-----------|---------|-------|
| JPEG | Photos (universal fallback) | baseline | no | no | all | encode with mozjpeg, quality 70-80 |
| PNG | Screenshots, line art, alpha | bigger | yes | no | all | lossless; huge for photos |
| WebP | Photos + graphics (default) | -25-35% | yes | yes | all modern (2020+) | safe default |
| AVIF | Photos (best ratio), heroes | -30-50% | yes | yes | Chrome/Edge/FF, Safari 16+ | slower encode; no progressive decode |
| SVG | Icons, logos, charts, diagrams | text-based | yes | yes | all | must sanitize user-supplied SVG |

Decision flow:

1. Icon/logo/chart that scales? -> SVG (minify with SVGO).
2. Photo/graphic where bytes matter? -> AVIF first, WebP fallback.
3. Need pixel-perfect UI screenshot? -> PNG (or lossless WebP).
4. Supporting truly ancient browsers? -> keep JPEG last in the `<picture>` chain.

### Fallback chain snippet

```html
<picture>
  <source type="image/avif" srcset="hero-1600.avif 1600w, hero-800.avif 800w"
          sizes="(max-width: 600px) 480px, 800px">
  <source type="image/webp" srcset="hero-1600.webp 1600w, hero-800.webp 800w"
          sizes="(max-width: 600px) 480px, 800px">
  <img src="hero-800.jpg" alt="Team at the annual offsite"
       width="1600" height="900" loading="eager" fetchpriority="high">
</picture>
```

### Compression targets

| Asset type | Target | Example flags |
|------------|--------|---------------|
| Content photo | <= 150-200 KB | `cwebp -q 75 in.png -o out.webp`; `avifenc -q 60` |
| Hero/LCP image | <= 250 KB | same, budget the bytes not the quality guess |
| Icon set | SVG <= 2 KB each, sprite when >10 | `svgo --multipass` |
| Screenshot PNG | <= 300 KB, or lossy WebP if UI gradients allow | `pngquant`/`oxipng` |

---

## 2. Responsive images syntax

Two descriptor systems — do not mix them:

- **Density descriptors `1x, 2x`** — for images rendered at a FIXED CSS size
  (logo in a header). Choose based on device pixel ratio.
- **Width descriptors `480w, 800w` + `sizes`** — for FLUID images. The
  browser reads `sizes`, computes the slot width, picks the smallest
  candidate >= that width (at current DPR).

```html
<!-- Fluid image: slots -->
<img
  src="post-800.avif"
  srcset="post-480.avif 480w, post-800.avif 800w, post-1600.avif 1600w"
  sizes="(max-width: 600px) 100vw, (max-width: 1200px) 50vw, 600px"
  width="1600" height="900"
  alt="…">
```

`src` is the fallback and must match one of the candidates. Generate 3-5
sizes (480/800/1200/1600/2000 w) rather than every width.

Common mistakes:

- `sizes` missing or wrong -> browser downloads the largest candidate.
- `sizes` claims a slot wider than the rendered layout -> wasted bytes.
- Forgetting `width`/`height` (or CSS `aspect-ratio`) -> CLS.
- `loading="lazy"` on the LCP/hero image -> late discovery, worse LCP.
  Use `loading="eager" fetchpriority="high"` there instead.
- `sizes` needed even for `x` descriptors? No — density selectors ignore it.

---

## 3. Font loading strategies

Budget: max 2 families, 4 files, woff2 only. Each font file should be a
subset (`pyftsubset`/fonttools or the CDN's unicode-range slicing).

### Strategy comparison

| Strategy | Behavior | Use when |
|----------|----------|----------|
| `font-display: swap` | fallback shown instantly, swaps when ready (may flash) | default for body text; pair with metric-matched fallback |
| `font-display: optional` | swap only if cached/local; no reflow ever | non-essential display faces; best CLS |
| `font-display: block` | invisible text up to ~3 s while loading | almost never (hurts LCP) |
| preload + swap | font request starts with HTML parse | the ONE primary text face |
| inline `@font-face` w/ base64 | no extra request but blocks CSS parse | tiny subset only (< 10 KB) |

### Preload + metric-compatible fallback

```html
<link rel="preload" href="/fonts/inter-var-subset.woff2" as="font"
      type="font/woff2" crossorigin>
```

```css
@font-face {
  font-family: "InterFallback";
  src: local("Arial");
  ascent-override: 90.44%; descent-override: 22.52%;
  line-gap-override: 0%; size-adjust: 107.12%;
  font-display: swap;
}
body { font-family: Inter, InterFallback, sans-serif; }
```

Overrides computed from a fallback-metrics generator keep the swap visually
stable — that keeps the font swap from contributing to CLS.

Rules of thumb:

- Preload only the face used in first paint; every preload steals bandwidth
  from something else — audit after adding.
- Use `unicode-range` subsets so pages only download glyphs they render.
- Self-host fonts (one origin, HTTP/2/3 multiplexing, full cache control).

---

## 4. Cache note for assets

Ship assets under content-hashed filenames (`hero.a1b2c3.avif`) with
`Cache-Control: max-age=31536000, immutable` — full header strategy lives in
the caching-strategies skill.
