# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T18:17:08Z_

---

## Metric diagnosis

### LCP
- **Value**: 4.3s
- **Threshold judgment**: Poor (>4.0s threshold)
- **Root causes**:
  - The LCP element is a 2.1MB hero image with no `preload` or `fetchpriority="high"` attribute
  - No `srcset`/`sizes` attributes to serve appropriately sized images for mobile
  - Image is not lazy-loaded as it's above the fold
  - Large render-blocking scripts in `<head>` delaying initial render
  - Image discovery happens late due to lack of preloading

### CLS
- **Value**: 0.28
- **Threshold judgment**: Poor (>0.25 threshold)
- **Root causes**:
  - Ad iframe injected at 1.8s with no reserved height
  - Promo banner inserted above content at 2.4s without proper space reservation
  - No dimensions set for dynamically injected content

### TBT
- **Value**: 480ms
- **Threshold judgment**: Poor (significantly above 200ms threshold)
- **Root causes**:
  - Three render-blocking scripts in head (total ~1.53MB)
  - Large bundle.js (1.2MB) blocking main thread
  - Analytics script (240KB) executing before page content
  - jQuery (90KB) loaded before needed

### TTFB
- **Value**: 1.1s
- **Threshold judgment**: Needs improvement (above 800ms threshold)
- **Root causes**:
  - No `Cache-Control` header on HTML response
  - No compression verification
  - No CDN in front of origin

## Remediation plan

| Fix | Metric(s) affected | Expected impact | Effort |
|-----|-------------------|-----------------|--------|
| Preload hero image with high fetchpriority | LCP | High | Low |
| Add srcset/sizes to hero image | LCP | High | Low |
| Set loading="eager" on hero image | LCP | Medium | Low |
| Add height/width to ad iframe | CLS | High | Low |
| Reserve space for promo banner | CLS | High | Low |
| Add defer to non-critical scripts | TBT, LCP | High | Medium |
| Move analytics script after content | TBT | Medium | Low |
| Implement image lazy loading for below-fold images | LCP | Medium | Medium |
| Add Cache-Control header | TTFB | Medium | Low |
| Implement compression | TTFB | Medium | Low |
| Bundle and optimize scripts | TBT | Medium | High |
| Remove unused jQuery if possible | TBT | Low | Medium |
| Add CDN in front of origin | TTFB | Medium | High |

## Verification

| Fix | Metric to re-measure | Target |
|-----|---------------------|--------|
| Preload hero image with high fetchpriority | LCP | <2.5s |
| Add srcset/sizes to hero image | LCP | <2.5s |
| Set loading="eager" on hero image | LCP | <2.5s |
| Add height/width to ad iframe | CLS | <0.1 |
| Reserve space for promo banner | CLS | <0.1 |
| Add defer to non-critical scripts | TBT | <200ms |
| Move analytics script after content | TBT | <200ms |
| Implement image lazy loading for below-fold images | LCP | <2.5s |
| Add Cache-Control header | TTFB | <800ms |
| Implement compression | TTFB | <800ms |
| Bundle and optimize scripts | TBT | <200ms |
| Remove unused jQuery if possible | TBT | <200ms |
| Add CDN in front of origin | TTFB | <800ms |
