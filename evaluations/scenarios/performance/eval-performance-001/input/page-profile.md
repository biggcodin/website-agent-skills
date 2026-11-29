# Page profile: https://example-store.com/landing

Environment: mobile device, emulated Fast 3G, lab run confirmed by field
data. All numbers below are from the same measurement session.

## Key metrics

| Metric | Value | Note |
|---|---|---|
| TTFB | 1.1s | Server response for the HTML document |
| FCP | 2.3s | First contentful paint |
| LCP | 4.3s | Element: hero banner `<img src="/hero.jpg">` |
| CLS | 0.28 | Two shifts captured |
| TBT | 480ms | During page load |

## Evidence collected

- **LCP element**: `/hero.jpg` is a 2.1MB JPEG, 2400px wide, rendered at
  1024px viewport width. No `srcset`/`sizes`, no `preload`, no lazy
  variant.
- **Layout shifts**: (1) a footer ad `<iframe>` is injected by the ad
  script at ~1.8s with no reserved height; (2) a promo banner is
  inserted above the product grid at ~2.4s, pushing content down.
- **Scripts**: `<head>` contains three render-blocking
  `<script src=...>` tags: `jquery.min.js` (90KB), `analytics.js`
  (240KB), `bundle.js` (1.2MB). No `defer`/`async`.
- **Images**: 14 content images below the fold, all JPEG, none with
  `loading="lazy"`.
- **Server**: response has no `Cache-Control` header; compression not
  verified; single origin, no CDN in front.
