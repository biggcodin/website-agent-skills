# Northwind Gear — URL classes, goals, and observed issues

Site facts: canonical host https://www.northwindgear.com, ~8,400 URLs,
templates: home, category, product, blog post, guide, campaign.
Evidence sources: May 2025 server logs, a 500-URL crawl, and manual
header checks. All observations below were verified on 2025-06-02.

## Goals per URL class

| URL class | Goal |
|---|---|
| /cart, /checkout, /account | never crawl |
| /search results pages | never crawl; zero indexable value |
| /blog/* (214 URLs) | must rank |
| /collections/*, /products/*, /guides/*, home | must rank |
| faceted ?filter=color&filter=size URLs | never crawl; no indexable value |
| ?sort= URLs | never crawl |
| ?page=N pagination | crawlable; each page independently indexable |
| /promos/* campaign pages | time-bound; ended campaigns should disappear from results |
| staging host | never crawl, never index, never public |
| utm_* tagged URLs | index only the clean URL |

## Observed issues (with evidence)

1. robots.txt contains `Disallow: /blog/` in both the `*` and `Googlebot`
   groups. The blog is a must-rank class and 214 blog URLs are still
   listed in sitemap.xml — blocked for crawling while announced for
   indexing.
2. /search URLs are doubly excluded: robots.txt has `Disallow: /search?`
   AND the responses send `X-Robots-Tag: noindex` (verified:
   `curl -sI "https://www.northwindgear.com/search?q=pack" | grep -i x-robots`).
   The two mechanisms must not be combined on the same URLs — pick one.
3. `Crawl-delay: 5` is set in both groups and again in a dedicated
   Googlebot group. The platform team added it "to slow Google down"
   after the January crawl spike.
4. Sitemap violations visible in the sample: /old-pricing redirects 301 to
   /pricing; /careers-2023 returns 404; https://staging.northwindgear.com/spring-sale
   is a staging URL; http://northwindgear.com/outdoor-gear uses the
   non-canonical host/scheme; /internal/holiday-teaser sends
   `X-Robots-Tag: noindex`.
5. Every lastmod in the file is 2025-01-15, including for pages that
   changed daily (campaign pages) and pages unchanged for two years.
6. Orphan report (`comm -23 sitemap_urls.txt linked.txt` over the full
   crawl):
   - /guides/daypack-sizing — zero internal inbound links (published
     without hub links; related guides exist that could link to it)
   - /promos/members-weekend — zero internal inbound links (paid social
     landing page, runs until June 30)
7. /promos/black-friday-2024 returns HTTP 200 with the copy "This event
   has ended" and no product links; it remains in the sitemap and still
   receives two internal links (footer campaign strip + a November blog
   post).
8. Parameters: server logs show 41,300 unique ?filter=color&filter=size
   style URLs crawled in May; robots.txt has no filter pattern.
   Pagination: every ?page=N URL carries
   `<link rel="canonical" href="...?page=1">` — deep pages are being
   de-indexed.
9. utm_* tagged URLs already canonical to the clean URL — no action
   needed.
10. staging.northwindgear.com: publicly resolvable, no authentication, no
    robots.txt of its own. The team believes it is "safe because nobody
    knows the hostname."
