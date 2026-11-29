---
id: eval-performance-001
domain: performance
title: Core Web Vitals diagnosis from a realistic page profile
version: "1.0"
skills-under-test:
  - performance/core-web-vitals
  - performance/web-performance-analysis
input-files:
  - input/page-profile.md
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Diagnose the provided page performance profile using the `core-web-vitals`
skill: map each Core Web Vitals metric to its most probable causes from
the evidence, and produce a prioritized remediation plan with expected
impact per fix. Do not invent measurements that are not in the profile.

## Real input

`input/page-profile.md` — a field-style profile of a storefront landing
page (mobile, throttled) with realistic LCP/CLS/TBT numbers and concrete
evidence: a 2.1MB hero JPEG, three render-blocking scripts, an
unreserved ad slot, no cache headers, and 14 non-lazy-loaded images.

## Required output

A Markdown document with:

1. `## Metric diagnosis` — one subsection per metric (LCP, CLS, TBT,
   TTFB): current value, threshold judgment (good/needs improvement/poor
   per CWV thresholds), root causes traced to the specific evidence.
2. `## Remediation plan` — a prioritized table: fix, metric(s) affected,
   expected impact (qualitative high/medium/low), effort.
3. `## Verification` — how to confirm each fix worked (which metric to
   re-measure and what target).

## Expected output (reference)

A strong output: attributes the 4.3s LCP primarily to the 2.1MB hero
JPEG (recommend resize to displayed width, modern format, quality
reduction, srcset/sizes, preload), the 0.28 CLS to the unreserved ad
iframe and late-inserted banner (fixed dimensions/aspect-ratio,
reserved space), the 480ms TBT to render-blocking scripts
(defer/async, split the 1.2MB bundle), and the 1.1s TTFB to missing
caching/compression/CDN. It prioritizes by user impact (LCP image and
CLS shifts first), and stays within the evidence given.

## Seeded anchors

```json
[
  {"id": "P1", "desc": "LCP 4.3s is driven by the 2.1MB unoptimized hero JPEG (2400px wide rendered at 1024px, no srcset, not preloaded) - requires image optimization recommendations"},
  {"id": "P2", "desc": "TBT 480ms is driven by three render-blocking scripts in <head> including a 1.2MB bundle - requires defer/async/code-splitting recommendations"},
  {"id": "P3", "desc": "CLS 0.28 is driven by the ad iframe and promo banner injected without reserved dimensions - requires fixed-size/aspect-ratio recommendations"},
  {"id": "P4", "desc": "TTFB 1.1s with no cache headers and no CDN - requires caching/compression/CDN recommendations"},
  {"id": "P5", "desc": "14 below-the-fold images with no lazy loading - requires loading=lazy recommendations"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Threshold judgments are correct per Core Web Vitals thresholds (LCP 4.3s = poor, CLS 0.28 = poor)"},
  {"id": "Q2", "desc": "Root causes are traced to the specific evidence in the profile, not generic advice"},
  {"id": "Q3", "desc": "Follows the required structure (Metric diagnosis / Remediation plan / Verification)"},
  {"id": "Q4", "desc": "Prioritization is justified by user impact and effort, and no measurements are invented beyond the profile"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["LCP", "CLS", "TBT"]},
  {"type": "regex", "pattern": "(?i)priority"},
  {"type": "regex", "pattern": "(?i)(2\\.1\\s*MB|2100\\s*KB)"},
  {"type": "regex", "pattern": "(?i)(defer|async|code.splitt)"}
]
```

## What a weak output looks like

Generic performance advice ("optimize images", "use a CDN") without
connecting causes to the given numbers, wrong threshold classifications,
a plan with no prioritization, or invented extra measurements (e.g.
claiming a specific Lighthouse score that is not in the input).

## Repeatability notes

Fixed committed profile; five fixed anchors; deterministic checks for
metric coverage and key evidence references.
