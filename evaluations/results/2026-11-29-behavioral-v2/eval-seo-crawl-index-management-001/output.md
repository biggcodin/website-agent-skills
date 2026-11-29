# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:31:06Z_

---

## Mechanism map

| URL class | Goal | Mechanism | Why |
|---|---|---|---|
| /cart, /checkout, /account | never crawl | robots.txt `Disallow` | Saves crawl budget; these URLs have no indexable content |
| /search results pages | never crawl; zero indexable value | `X-Robots-Tag: noindex` | Search results are dynamic with no static value; crawlers should follow but not index |
| /blog/* (214 URLs) | must rank | Remove robots.txt `Disallow` | Blog content is valuable for SEO and should be crawled and indexed |
| /collections/*, /products/*, /guides/*, home | must rank | None (keep crawlable and indexable) | These are core content pages that should be discoverable and rankable |
| faceted ?filter=color&filter=size URLs | never crawl; no indexable value | robots.txt `Disallow: /*?filter=` | These parameter combinations create infinite URLs with no unique content |
| ?sort= URLs | never crawl | robots.txt `Disallow: /*?sort=` | Sorting parameters don't create unique content worth indexing |
| ?page=N pagination | crawlable; each page independently indexable | Remove canonical to page 1 | Each pagination page should be independently discoverable and indexable |
| /promos/black-friday-2024 | time-bound; ended campaigns should disappear from results | 410 Gone | This campaign has ended and should be removed from the index |
| staging host | never crawl, never index, never public | robots.txt `Disallow: /` + authentication | Staging should never be publicly accessible; robots.txt alone isn't enough |
| utm_* tagged URLs | index only the clean URL | Already canonicalized | Clean URLs should be indexed; tracking parameters add no value |
| /old-pricing | Redirected to /pricing | 301 redirect | Properly signals the permanent move to search engines |
| /careers-2023 | Returns 404 | Remove from sitemap | 404 pages should not be in sitemaps |
| /guides/daypack-sizing | Zero internal inbound links | Add internal links from related guides | Orphan content should be discoverable through related content |
| /promos/members-weekend | Zero internal inbound links | Documented as paid social landing page | Temporary landing pages with limited discoverability needs |

## Corrected robots.txt

```text
# northwindgear.com robots.txt
# corrected 2025-06-23 for proper crawl/index management
User-agent: *
# Never crawl paths with no indexable value
Disallow: /cart
Disallow: /checkout
Disallow: /account
Disallow: /search?
Disallow: /*?sort=
Disallow: /*?filter=
# Keep blog content discoverable and crawlable
# Removed: Disallow: /blog/
# Pagination should be crawlable
# Removed: canonical rules that forced all pages to page=1
# Staging should never be accessible
Disallow: /staging/
Sitemap: https://www.northwindgear.com/sitemap.xml

# Dedicated Googlebot group (simplified)
User-agent: Googlebot
# Never crawl paths with no indexable value
Disallow: /cart
Disallow: /checkout
Disallow: /account
Disallow: /search?
Disallow: /*?sort=
Disallow: /*?filter=
# Keep blog content discoverable and crawlable
# Removed: Disallow: /blog/

# Allow ad landing verification
User-agent: Mediapartners-Google
Disallow:

# Aggressive SEO tools observed hammering the site
User-agent: AhrefsBot
Disallow: /
```

## Sitemap fixes

| <loc> | Violation | Action |
|---|---|---|
| https://www.northwindgear.com/old-pricing | 301 redirect to /pricing | Remove from sitemap |
| https://www.northwindgear.com/careers-2023 | Returns 404 | Remove from sitemap |
| https://staging.northwindgear.com/spring-sale | Staging URL | Remove from sitemap |
| http://northwindgear.com/outdoor-gear | Non-canonical host/scheme | Replace with https://www.northwindgear.com/outdoor-gear |
| https://www.northwindgear.com/internal/holiday-teaser | X-Robots-Tag: noindex | Remove from sitemap |
| https://www.northwindgear.com/blog/water-filter-guide | lastmod not updated | Update with actual last modification date |
| https://www.northwindgear.com/blog/layering-101 | lastmod not updated | Update with actual last modification date |
| https://www.northwindgear.com/promos/black-friday-2024 | Ended campaign with "This event has ended" | Remove from sitemap |

## Orphan resolutions

| Orphan | Fix | Reason |
|---|---|---|
| /guides/daypack-sizing | Add internal links from /guides/daypack-comparison and /guides/backpack-fit-guide | Related guides should cross-reference each other for better user experience and SEO |
| /promos/members-weekend | Documented as paid social landing page | Temporary campaign landing page with limited discoverability needs; will be removed after June 30 |

## Conflict and nuance notes

For /search URLs, the current implementation uses both robots.txt `Disallow: /search?` AND `X-Robots-Tag: noindex`. This is a conflict that must be resolved. According to the skill's guidance, these mechanisms should never be combined on the same URLs because the disallow blocks reading the noindex, and the URL can linger in results. The correct approach is to use only `X-Robots-Tag: noindex` for search results, allowing crawlers to follow these URLs (which may contain valuable product links) while preventing the search results themselves from being indexed.

The `Crawl-delay: 5` directive has been removed from all user-agent groups. While it is honored by Bing/Yandex, Google explicitly ignores it [confirmed] and never relied on it for rate limiting. The January crawl spike should be addressed through proper crawl budget management (disallowing non-indexable parameter paths) rather than ineffective crawl-delay directives.
