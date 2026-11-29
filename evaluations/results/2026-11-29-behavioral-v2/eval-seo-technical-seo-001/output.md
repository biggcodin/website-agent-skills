# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:40:17Z_

---

## Findings

| # | Severity | Finding | Evidence | Fix |
|---|---|---|---|---|
| 1 | Critical | /collections/all page has conflicting indexability signals (X-Robots-Tag: noindex but meta robots: index,follow) and is the primary gear listing | X-Robots-Tag: noindex<br><meta name="robots" content="index,follow"> | Remove the X-Robots-Tag: noindex header from /collections/all |
| 2 | Critical | Case-variant canonicalization: /Home and /home both return 200 with self-referencing canonical tags | https://www.acmeroasters.com/Home returns 200 with <link rel="canonical" href="https://www.acmeroasters.com/Home"><br>https://www.acmeroasters.com/home returns 200 with <link rel="canonical" href="https://www.acmeroasters.com/home"> | 301 redirect /Home to /home and update internal links in email campaigns |
| 3 | Major | Sale URL redirect chain has 3 hops with an initial 302 instead of 301 | HTTP/1.1 302 Found<br>Location: https://www.acmeroasters.com/sale-coffee<br>HTTP/1.1 301 Moved Permanently<br>Location: https://www.acmeroasters.com/collections/sale-coffee<br>HTTP/1.1 301 Moved Permanently<br>Location: https://www.acmeroasters.com/collections/coffee-deals | Replace the 302 with a 301 and eliminate the intermediate redirects by pointing /sale directly to /collections/coffee-deals |
| 4 | Major | hreflang reciprocity broken: UK page returns no hreflang set, German page references UK with "en-uk" and no x-default | German page: <link rel="alternate" hreflang="de" href="https://www.acmeroasters.com/de/"><br><link rel="alternate" hreflang="en-uk" href="https://www.acmeroasters.com/uk/"><br>UK page: (no output) | Fix hreflang reciprocity by ensuring both pages return the full set, add x-default, and change "en-uk" to "en-gb" |
| 5 | Major | Sitemap lists a 404 URL (/pricing-decimal) and a URL that redirects (/blog/aero-press-guide-2023) | https://www.acmeroasters.com/sitemap.xml lists /pricing-decimal which returns 404<br>/blog/aero-press-guide-2023 redirects to /blog/aero-press-guide | Regenerate sitemap from only 200-canonical URLs without redirects or 404s |
| 6 | Minor | Discontinued product page returns 200 with "no longer exists" message | https://www.acmeroasters.com/discontinued/chemex-8cup returns 200 with "Sorry, this product no longer exists." | Return 410 (Gone) status for discontinued products |

## Score

- Critical: 2 × 25 = 50
- Major: 4 × 10 = 40
- Minor: 1 × 3 = 3
- Total penalties: 93
- Technical category score: 100 - 93 = 7

## Not tested

Rendering parity of the headless build could not be tested as no headless browser was available in this engagement. The raw-HTML checks above are all from server responses. Since Google renders JavaScript with a queue/delay and other crawlers may never execute JavaScript, this represents a significant knowledge gap that should be addressed as soon as possible.

## Fix order

1. Remove the X-Robots-Tag: noindex header from /collections/all to allow the primary gear listing to be indexed
2. 301 redirect /Home to /home and update internal links in email campaigns to eliminate case-variant canonicalization
3. Replace the 302 with a 301 in the sale URL redirect chain and eliminate intermediate redirects by pointing /sale directly to /collections/coffee-deals
4. Fix hreflang reciprocity by ensuring both German and UK pages return the full set, add x-default, and change "en-uk" to "en-gb"
5. Regenerate sitemap from only 200-canonical URLs without redirects or 404s
6. Return 410 (Gone) status for discontinued products
