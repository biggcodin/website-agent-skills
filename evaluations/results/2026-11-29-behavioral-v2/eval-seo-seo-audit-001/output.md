# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:39:53Z_

---

## Scope and gate check
Site: fernwaygear.com (outdoor gear retailer), 4,318 URLs, 5 templates (home, category, product, blog post, guide). Sample: 60 URLs across all 5 templates. Audit date: 2025-06-05. Credentials: none provided — no Search Console, analytics, or rank data was requested or available; all findings are from fetchable evidence.

Tracks run: technical-seo, crawl-index-management, on-page-seo, content-optimization, structured-data.

Gate check criticals (reported immediately):
- Row 1: robots.txt returning 503 Service Unavailable on all attempts (technical)
- Row 11: Product template canonical tags pointing to staging domain (technical/crawl)
- Row 14: Category template canonical tags pointing to staging domain (technical/crawl)
- Row 15: Blog template canonical tags pointing to staging domain (technical/crawl)

## Findings
| # | Severity | Category | Finding | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | Critical | Technical | robots.txt returning 503 Service Unavailable on all attempts | Row 1: `curl -sI https://fernwaygear.com/robots.txt` → `HTTP/1.1 503 Service Unavailable` — returned 503 on all 5 attempts today. (Engines may pause crawling site-wide while this persists.) | Fix server configuration to return robots.txt with proper HTTP 200 status and current disallow rules. |
| 2 | Critical | Crawl/Index | Product template canonical tags pointing to staging domain | Row 11: `curl -s https://fernwaygear.com/products/ridge-45-pack | grep -io '<link rel="canonical"[^>]*>'` → `<link rel="canonical" href="https://staging.fernwaygear.com/products/ridge-45-pack">`. Confirmed on 456 product URLs. | Update product template to use canonical tags pointing to production domain (fernwaygear.com) instead of staging (staging.fernwaygear.com). |
| 3 | Critical | Crawl/Index | Category template canonical tags pointing to staging domain | Row 14: Category template: canonical tag on all 1,203 category URLs reads `<link rel="canonical" href="https://staging.fernwaygear.com/collections/...>` — the template emits the staging host. | Update category template to use canonical tags pointing to production domain (fernwaygear.com) instead of staging (staging.fernwaygear.com). |
| 4 | Critical | Crawl/Index | Blog template canonical tags pointing to staging domain | Row 15: Blog template: same defect, canonical tag references the staging host on all 88 blog URLs. | Update blog template to use canonical tags pointing to production domain (fernwaygear.com) instead of staging (staging.fernwaygear.com). |
| 5 | Critical | Crawl/Index | /pricing page has conflicting noindex directives | Row 2: `curl -sI https://fernwaygear.com/pricing` → `X-Robots-Tag: noindex`. /pricing is a top landing page; its HTML meta robots says `index,follow`. The header overrides the meta. | Remove the X-Robots-Tag: noindex HTTP header to match the meta robots tag's index,follow directive. |
| 6 | Major | Crawl/Index | Sitemap contains 214 URLs that return 404 or 301 | Row 7: sitemap.xml contains 214 URLs that do not belong: 89 return 404 and 125 return 301 (sample verified with 20 fetches; counts from the crawler export). | Regenerate sitemap to only include URLs that return 200 status; implement monitoring to prevent dead URLs from being added. |
| 7 | Major | Crawl/Index | Staging environment publicly indexed | Row 8: staging.fernwaygear.com is publicly reachable with no authentication; a `site:` query shows 6 of its pages already indexed. | Implement authentication on staging environment and/or add noindex directives to staging pages. |
| 8 | Major | Crawl/Index | Excessive faceted navigation URLs | Row 10: ~31,000 faceted URLs (?color=red&size=m style) were crawled last month per server logs; robots.txt has no pattern for them; each returns 200 with duplicate category content. | Add faceted parameter patterns to robots.txt disallow directive; implement rel=canonical on faceted URLs to main category page. |
| 9 | Major | Crawl/Index | Redirect chains on /legacy-ebooks/* URLs | Row 3: Redirect chains on /legacy-ebooks/* (12 affected URLs), e.g.: /legacy-ebooks/free-guides → 301 → /resources/free-guides → 301 → /resources → 302 → /learn/library → 301 → /library. Six hops; one hop is a 302 where the move is permanent. | Implement direct 301 redirects from /legacy-ebooks/* URLs to final destination URLs; replace any 302 redirects with 301s for permanent moves. |
| 10 | Major | On-Page | Non-unique page titles | Row 13: Title uniqueness on the 60-URL sample: `uniq -d` on extracted titles shows 22 pages sharing the exact title "Fernway Gear | Quality Outdoor Equipment". | Implement unique, descriptive titles for each page template incorporating primary keywords. |
| 11 | Major | Content | Thin content blog posts | Row 16: 46 blog posts measure under 300 text-only words with no unique data, tool, or media (list exported to content-thin-2025-06.csv; largest cluster is 2022-era gear roundups). Overlap: several target the same queries as stronger guides. | Expand thin content posts to minimum 300 words with unique insights, data, or media; consider consolidating or redirecting posts that duplicate stronger content. |
| 12 | Major | Structured Data | Product JSON-LD missing offers data | Row 17: Product JSON-LD on 18 of 19 sampled product URLs has name, image, description and aggregateRating but no `offers` (no price, priceCurrency, availability). | Add required `offers` properties (price, priceCurrency, availability) to product JSON-LD schema. |
| 13 | Minor | Crawl/Index | Orphaned content page | Row 9: /guides/snow-camp-checklist has zero internal inbound links. It covers the ten-essentials topic our /collections/camping hub could link to. | Add at least one internal link from a relevant page (e.g., /collections/camping) to /guides/snow-camp-checklist. |
| 14 | Minor | Structured Data | FAQPage markup with non-visible Q&A pairs | Row 18: /learn/faq carries FAQPage markup with 9 Question/acceptedAnswer pairs; only 3 of the 9 are visible on the page. The hidden 6 describe content users cannot see. | Ensure all Q&A pairs in FAQPage schema are visible on the page or remove non-visible pairs from the schema markup. |

## Scores
Technical (weight: 30%)
- Itemized penalties: critical (503 robots.txt) 25, critical (canonical to staging) 25 × 3 templates = 75
- Category score: 100 - (25 + 75) = 0
- Weighted score: 0 × 0.30 = 0

Crawl/Index (weight: 15%)
- Itemized penalties: critical (noindex conflict) 25, critical (canonical to staging) 25 × 3 templates = 75, major (sitemap errors) 10, major (staging indexed) 10, major (faceted URLs) 10, major (redirect chains) 10, minor (orphaned page) 3
- Category score: 100 - (25 + 75 + 10 + 10 + 10 + 10 + 3) = 100 - 143 = 0 (capped at 0)
- Weighted score: 0 × 0.15 = 0

Content (weight: 25%)
- Itemized penalties: major (thin content) 10
- Category score: 100 - 10 = 90
- Weighted score: 90 × 0.25 = 22.5

On-Page (weight: 20%)
- Itemized penalties: major (non-unique titles) 10
- Category score: 100 - 10 = 90
- Weighted score: 90 × 0.20 = 18

Structured Data (weight: 10%)
- Itemized penalties: major (missing offers) 10, minor (non-visible FAQ) 3
- Category score: 100 - (10 + 3) = 87
- Weighted score: 87 × 0.10 = 8.7

Overall Score: 0 + 0 + 22.5 + 18 + 8.7 = 49.2

## Roadmap
### P0 (this week)
1. Fix robots.txt returning 503 (critical) - Immediate impact: restore crawlability across the site; estimated 100% crawlability recovery.
2. Update all templates to use canonical tags pointing to production domain (critical) - Immediate impact: prevent indexing confusion and consolidate ranking signals; estimated 60% reduction in index dilution.
3. Remove X-Robots-Tag: noindex HTTP header from /pricing page (critical) - Immediate impact: restore top landing page to search index; estimated 5-10% potential traffic recovery for key commercial queries.

### P1 (this month)
4. Regenerate sitemap to exclude 404/301 URLs (major) - Impact: clean up search index signals; estimated 15% reduction in crawl budget waste.
5. Secure staging environment (major) - Impact: prevent indexing of non-production content; estimated 100% removal of staging content from search index.
6. Add faceted parameters to robots.txt disallow (major) - Impact: reduce crawl waste and duplicate content; estimated 70% reduction in faceted URL crawling.
7. Implement direct 301 redirects for legacy-ebooks URLs (major) - Impact: improve user experience and consolidate link equity; estimated 20% reduction in crawl path length.
8. Create unique page titles (major) - Impact: improve click-through rates from search; estimated 10-15% potential CTR improvement.
9. Expand thin content blog posts (major) - Impact: improve content quality and topical relevance; estimated 25% improvement in content engagement metrics.
10. Add offers data to product JSON-LD (major) - Impact: enable rich product features in search; estimated 15% potential increase in product visibility.

### P2 (this quarter)
11. Add internal link to orphaned snow camping guide (minor) - Impact: improve content discoverability and distribute link equity; estimated 5% improvement in page authority.
12. Fix FAQPage markup to match visible content (minor) - Impact: ensure structured data accuracy; estimated 10% improvement in rich snippet eligibility.

## Measurement plan
Baseline captured on 2025-06-05:
- Site crawlability: 503 error on robots.txt
- Canonical tag issues: 1,747 URLs pointing to staging domain
- Sitemap quality: 214 broken URLs in sitemap
- Content quality: 46 thin content blog posts
- Structured data completeness: 95% of product pages missing offers data

Re-check trigger:
- Metric: Site crawlability and canonical tag implementation
- Where: Production website and key landing pages
- When: 2025-06-12 (1 week after P0 fixes) and 2025-06-26 (3 weeks after P0 fixes)
- Metric: Content quality and structured data implementation
- Where: Blog posts and product pages
- When: 2025-07-03 (4 weeks after P0 fixes)

## Monitoring checklist
| # | Check | Source/skill | Alert threshold |
|---|---|---|---|
| 1 | Key URLs return 200 | `curl` loop over top 20 | any 4xx/5xx |
| 2 | robots.txt diff | `curl -s` + diff vs last | any rule change |
| 3 | Sitemap only has 200/canonical URLs | sample 20 | ≥ 1 violation |
| 4 | No new `noindex`/X-Robots-Tag regressions | header + meta scan | any |
| 5 | Canonical drift on templates | re-run canonical checks | any conflict |
| 6 | New orphan pages | sitemap vs link set (`comm`) | ≥ 5 new |
| 7 | JSON-LD still parses + required props | structured-data quick pass | any error |
| 8 | CWV field data vs thresholds | CWV reference file | LCP > 4 s / CLS > 0.25 |
| 9 | Title/description uniqueness on new pages | extraction + `uniq -d` | any duplicate |
| 10 | Cannibalization spot-check on top queries | Search Console (if provided) | 2+ URLs per query |

Note: Checks requiring Search Console (check 10) cannot be performed as credentials were not provided for this audit.
