# Technical Audit Checklist

Deep supporting material for the `technical-seo` skill: the full
crawl/index/render audit checklist with pass conditions and severity. Use one
row per URL sampled. Record evidence for every row — an unchecked box without
evidence is not a finding.

## How to use

- Run per URL sampled (20–50 URLs stratified by template) unless a row is
  site-wide.
- Evidence format: `URL + what was observed` (status line, header, tag, DOM
  string). Keep raw command output in the audit appendix.
- Severity drives scoring: critical 25 / major 10 / minor 3 penalties per the
  shared standard (`../../../standards/seo-standards.md`).

## A. Crawl access (site-wide)

| ID | Check | Verify with | Pass condition | Severity if failed |
|---|---|---|---|---|
| A1 | robots.txt reachable | `curl -s -A "Mozilla/5.0" https://example.com/robots.txt` | 200 or 404 (4xx = unrestricted); never 5xx | 5xx = critical |
| A2 | robots.txt does not block content paths | inspect rules against key paths | No `Disallow` matching key content | critical |
| A3 | robots.txt does not block rendering assets | rules vs `/css`, `/js`, image paths | CSS/JS/images crawlable | major |
| A4 | `Sitemap:` directive present | same fetch | Absolute sitemap URL(s) listed | minor |
| A5 | Host resolution: www vs non-www, http vs https | `curl -sI https://example.com` | One host 301s to the other; https everywhere | major |

## B. Sitemaps (site-wide)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| B1 | XML well-formed, correct namespace | `curl -s <sitemap-url> \| head -20` | `<urlset>` with sitemap.org namespace | major |
| B2 | Size limits | count `<url>` entries; file size | ≤ 50,000 URLs, ≤ 50 MB uncompressed | major |
| B3 | URL quality | sample 10: `curl -s -o /dev/null -w "%{http_code}" <u>` | All 200, non-redirect, canonical, indexable | major |
| B4 | `lastmod` honesty | compare timestamps to known changes | Present only where content changed | minor |

## C. Status codes and redirects (per URL)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| C1 | Final status | `curl -s -o /dev/null -w "%{http_code}" -L <url>` | 200 for live pages; 404/410 for removed | major |
| C2 | Chain length | `curl -sIL <url> \| grep -iE "^HTTP\|location"` | 0–1 hops | major (≥3 hops or loop = critical) |
| C3 | Permanent moves use 301/308 | inspect hop statuses | No 302/307 for permanent moves | minor |
| C4 | Soft-404 detection | fetch body, search for "not found" phrasing | 404/410 status when page does not exist | major |
| C5 | Gzip/brotli compression | `curl -sI -H "Accept-Encoding: gzip" <url>` | `Content-Encoding` set | minor |

## D. Canonicalization and duplicates (per URL + variants)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| D1 | Canonical tag present and absolute | `curl -s <url> \| grep -io '<link rel="canonical"[^>]*>'` | One tag, absolute URL | major |
| D2 | Variant consistency | fetch http/https, www, trailing slash, case, params | All variants 301 or same canonical | critical on conflict |
| D3 | Canonical not a redirect target mismatch | fetch canonical URL | Canonical URL returns 200 itself | critical |
| D4 | Duplicate templates (e.g., print views, params) | compare titles/bodies of suspected duplicates | Duplicates canonicalized or blocked | major |

## E. Indexing controls (per URL)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| E1 | Meta robots | `curl -s <url> \| grep -io '<meta name="robots"[^>]*>'` | No `noindex` on should-rank pages | critical |
| E2 | X-Robots-Tag header | `curl -sI <url> \| grep -i x-robots-tag` | No `noindex` (overrides meta) | critical |
| E3 | Intentional exclusions are deliberate | match against index-control plan | Every exclusion documented | major |
| E4 | Pagination handling | inspect page 2+ canonicals | Self-referencing canonicals (best practice) | minor |

## F. Rendering and JS (5 template URLs, headless fetch)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| F1 | Primary content in raw HTML | grep unique body string in source | Present without JS | major |
| F2 | Title/canonical present without JS | same method | Present in raw HTML | critical if missing |
| F3 | Links in raw HTML | `grep -oE 'href="[^"]*"'` on source | Navigation links crawlable | major |
| F4 | No content locked behind interaction | rendered DOM vs raw diff | Key content not click-gated | major |
| F5 | CWV red flags | thresholds in `../../../references/core-web-vitals-thresholds.md` | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (field data) | major if poor |

## G. Architecture and internal links (site-wide)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| G1 | Click depth of key pages | follow `<a href>` from homepage | ≤ 3 clicks | minor |
| G2 | No orphan key pages | sitemap set minus crawl-discovered set | Every key page internally linked | major |
| G3 | Broken internal links | sample crawl, collect `href`s, check statuses | No 4xx/5xx internal links | minor |

## H. International (only if multilingual)

| ID | Check | Verify with | Pass condition | Severity |
|---|---|---|---|---|
| H1 | hreflang format | `curl -s <url> \| grep -io '<link rel="alternate" hreflang="[^"]*"'` | ISO 639-1 + optional ISO 3166-1 alpha-2 | major |
| H2 | Reciprocity | fetch each cluster member | Full set on every member, absolute URLs | major |
| H3 | `x-default` | same fetch | Exactly one per cluster | minor |

## I. Migration-specific (before/after a move)

- URL map complete: every old URL maps to the closest new URL (1:1 `301`s).
- Old URLs return `301`, not 404/200, for at least 12 months.
- Canonicals, sitemap, hreflang, and structured data all reference new URLs only.
- Search Console change-of-address submitted (if the user has access).

## Evidence log template

```
| Date | Check ID | URL | Command/output excerpt | Result | Severity |
```

Keep one log per audit; link it from the report appendix so every score is
reproducible.
