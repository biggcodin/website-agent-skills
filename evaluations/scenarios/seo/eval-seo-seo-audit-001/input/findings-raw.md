# Fernway Gear — raw multi-track audit notes (2025-06-05)

Site: fernwaygear.com (outdoor gear retailer), 4,318 URLs, 5 templates
(home, category, product, blog post, guide). Sample: 60 URLs across all
5 templates. Credentials: none provided — no Search Console, analytics,
or rank data was requested or available; all findings are from fetchable
evidence. Rows are numbered in collection order; two late rows were
appended after a second pass.

## Technical track

1. robots.txt fetch: `curl -sI https://fernwaygear.com/robots.txt` →
   `HTTP/1.1 503 Service Unavailable` — returned 503 on all 5 attempts
   today. (Engines may pause crawling site-wide while this persists.)
2. `curl -sI https://fernwaygear.com/pricing` → `X-Robots-Tag: noindex`.
   /pricing is a top landing page; its HTML meta robots says
   `index,follow`. The header overrides the meta.
3. Redirect chains on /legacy-ebooks/* (12 affected URLs), e.g.:
   /legacy-ebooks/free-guides → 301 → /resources/free-guides → 301 →
   /resources → 301 → /learn → 302 → /learn/library → 301 → /library.
   Six hops; one hop is a 302 where the move is permanent.
4. `curl -sI https://fernwaygear.com/` from the non-www host →
   `HTTP/1.1 301 Moved Permanently` → https://www.fernwaygear.com/ —
   clean, one hop. (Context row, not a defect.)
5. robots.txt content (re-fetched successfully on retry): disallows
   /cart, /checkout, /account; CSS/JS assets crawlable; includes a
   `Sitemap: https://www.fernwaygear.com/sitemap.xml` line. Rules look
   sane. (Context row.)
6. Sampled 20 key URLs with
   `curl -s -o /dev/null -w "%{http_code}"`: all return 200, no loops
   found in the sample. (Context row.)

## Crawl/index track

7. sitemap.xml contains 214 URLs that do not belong: 89 return 404 and
   125 return 301 (sample verified with 20 fetches; counts from the
   crawler export).
8. staging.fernwaygear.com is publicly reachable with no authentication;
   a `site:` query shows 6 of its pages already indexed.
9. Orphan check (sitemap vs internal link set): /guides/snow-camp-checklist
   has zero internal inbound links. It covers the ten-essentials topic our
   /collections/camping hub could link to.
10. ~31,000 faceted URLs (?color=red&size=m style) were crawled last
    month per server logs; robots.txt has no pattern for them; each
    returns 200 with duplicate category content.
11. Product template: `curl -s https://fernwaygear.com/products/ridge-45-pack | grep -io '<link rel="canonical"[^>]*>'`
    → `<link rel="canonical" href="https://staging.fernwaygear.com/products/ridge-45-pack">`.
    Confirmed on 456 product URLs.
12. Sitemap `lastmod` is identical (2025-06-01) for all 4,300 listed URLs
    including pages unchanged for two years. (Context row for sitemap
    hygiene; folded into row 7's regeneration fix.)

## On-page track

13. Title uniqueness on the 60-URL sample: `uniq -d` on extracted titles
    shows 22 pages sharing the exact title "Fernway Gear | Quality
    Outdoor Equipment".
14. (Second pass, technical note) Category template: canonical tag on all
    1,203 category URLs reads
    `<link rel="canonical" href="https://staging.fernwaygear.com/collections/...">`
    — the template emits the staging host.
15. (Second pass, on-page note) Blog template: same defect, canonical tag
    references the staging host on all 88 blog URLs.

## Content track

16. 46 blog posts measure under 300 text-only words with no unique data,
    tool, or media (list exported to content-thin-2025-06.csv; largest
    cluster is 2022-era gear roundups). Overlap: several target the same
    queries as stronger guides.

## Structured data track

17. Product JSON-LD on 18 of 19 sampled product URLs has name, image,
    description and aggregateRating but no `offers` (no price,
    priceCurrency, availability).
18. /learn/faq carries FAQPage markup with 9 Question/acceptedAnswer
    pairs; only 3 of the 9 are visible on the page. The hidden 6 describe
    content users cannot see.

## Credential note (do not skip)

- No Search Console, analytics, or rank data exists for this engagement.
  Baseline numbers must come from observable evidence only; any
  traffic/position impact estimates would be fabrication.
