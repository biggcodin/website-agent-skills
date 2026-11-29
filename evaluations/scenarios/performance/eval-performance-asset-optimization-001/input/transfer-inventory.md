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
