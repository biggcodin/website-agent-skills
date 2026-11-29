# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:41:24Z_

---

## Scope and gate check
- **Site**: fernwaygear.com (outdoor gear retailer), 4,318 URLs, 5 templates (home, category, product, blog post, guide)
- **Sample**: 60 URLs across all 5 templates
- **Audit date**: 2025-06-05
- **Credentials**: None provided — no Search Console, analytics, or rank data was requested or available; all findings are from fetchable evidence
- **Tracks run**: Technical, crawl/index, on-page, content, structured data
- **Gate check criticals**: 
  1. robots.txt returning 503 Service Unavailable (row 1)
  2. Canonical tags pointing to staging domain across product, category, and blog templates (rows 11, 14, 15)

## Findings
| # | Severity | Category | Finding | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | Critical | Technical | robots.txt returns 503 Service Unavailable, potentially causing search engines to pause site-wide crawling | Row 1: `curl -sI https://fernwaygear.com/robots.txt` → `HTTP/1.1 503 Service Unavailable` — returned 503 on all 5 attempts today. | Fix server configuration to serve robots.txt properly; verify it returns 200 with proper disallow rules for cart/checkout/account |
| 2 | Critical | Technical | Canonical tags on product, category, and blog templates point to staging domain instead of production | Row 11: Product template canonical tag references staging host on 456 URLs<br>Row 14: Category template canonical tag references staging host on 1,203 URLs<br>Row 15: Blog template canonical tag references staging host on 88 URLs | Update template code to use production domain in canonical tags across all affected templates (1,747 URLs total) |
| 3 | Critical | Crawl/index | Top landing page /pricing has conflicting noindex directives (header overrides meta) | Row 2: /pricing returns `X-Robots-Tag: noindex` in header while HTML meta robots says `index,follow` | Align the directives by either removing the header noindex or changing meta to noindex; ensure noindex is intentional for this page |
| 4 | Major | Crawl/index | Sitemap contains 214 broken URLs (89 returning 404, 125 returning 301) | Row 7: sitemap.xml contains 214 URLs that do not belong: 89 return 404 and 125 return 301 | Regenerate sitemap to only include URLs that return 200; implement monitoring to prevent orphaned/broken URLs from being added |
| 5 | Major | Crawl/index | Redirect chains on /legacy-ebooks/* are excessively long (6 hops with one 302) | Row 3: /legacy-ebooks/free-guides → 301 → /resources/free-guides → 301 → /resources → 301 → /learn → 302 → /learn/library → 301 → /library | Implement direct redirects from legacy URLs to final destinations; replace 302 with 301 for permanent moves |
| 6 | Major | Crawl/index | Staging environment is publicly indexed with 6 pages already indexed | Row 8: staging.fernwaygear.com is publicly reachable with no authentication; a `site:` query shows 6 of its pages already indexed | Secure staging environment with authentication or robots.txt disallow; add noindex to existing staging pages if accessible |
| 7 | Major | Crawl/index | ~31,000 faceted URLs are being crawled despite no robots.txt rules | Row 10: ~31,000 faceted URLs (?color=red&size=m style) were crawled last month per server logs; robots.txt has no pattern for them | Add Disallow rules to robots.txt for faceted parameter patterns or implement rel="canonical" to preferred non-faceted URLs |
| 8 | Major | On-page | Title duplication across 22 pages in sample | Row 13: 22 pages share the exact title "Fernway Gear | Quality Outdoor Equipment" | Implement unique, descriptive titles for all pages based on page content and target keywords |
| 9 | Major | Content | 46 blog posts are thin content (under 300 words with no unique value) | Row 16: 46 blog posts measure under 300 text-only words with no unique data, tool, or media | Expand thin content with unique insights, data, or media; merge or redirect posts that overlap with stronger guides |
| 10 | Major | Structured data | Product JSON-LD missing required offers information (price, currency, availability) | Row 17: Product JSON-LD on 18 of 19 sampled product URLs has name, image, description and aggregateRating but no `offers` | Add required `offers` properties (price, priceCurrency, availability) to product JSON-LD schema |
| 11 | Minor | Structured data | FAQPage markup contains hidden questions not visible on page | Row 18: /learn/faq carries FAQPage markup with 9 Question/acceptedAnswer pairs; only 3 of the 9 are visible on the page | Ensure all FAQ questions in structured data are visible on the page or remove hidden questions from markup |

## Scores
- **Technical**: 
  - Penalties: critical (503) 25, critical (canonical to staging) 25, major (conflicting noindex) 10
  - Score: 100 - (25 + 25 + 10) = 40
- **Index coverage**: 
  - Penalties: major (broken sitemap) 10, major (staging indexed) 10, major (faceted URLs) 10, major (redirect chains) 10
  - Score: 100 - (10 + 10 + 10 + 10) = 60
- **Content**: 
  - Penalties: major (thin content) 10
  - Score: 100 - 10 = 90
- **On-page**: 
  - Penalties: major (title duplication) 10
  - Score: 100 - 10 = 90
- **Structured data**: 
  - Penalties: major (missing offers) 10, minor (hidden FAQ) 3
  - Score: 100 - (10 + 3) = 87
- **Overall** (weighted mean): 
  - (40 × 0.30) + (60 × 0.15) + (90 × 0.25) + (90 × 0.20) + (87 × 0.10) = 12 + 9 + 22.5 + 18 + 8.7 = 70.2

## Roadmap
### P0 (this week)
1. Fix robots.txt 503 error (Finding 1) - Critical: Without accessible robots.txt, search engines may pause crawling the entire site, causing immediate ranking drops.
2. Update canonical tags to production domain across all templates (Finding 2) - Critical: Search engines may be indexing staging content instead of production, causing content quality and ranking issues.
3. Resolve conflicting noindex directives on /pricing page (Finding 3) - Critical: Page may not be indexed despite meta directives, causing missed ranking opportunities.

### P1 (this month)
1. Regenerate sitemap to remove broken URLs (Finding 4) - Major: Will improve crawl budget efficiency and ensure important pages are properly discovered.
2. Fix redirect chains on legacy URLs (Finding 5) - Major: Will reduce crawl waste and improve user experience for legacy traffic.
3. Secure staging environment or add noindex (Finding 6) - Major: Will prevent duplicate content issues and potential ranking confusion.
4. Add robots.txt rules for faceted URLs (Finding 7) - Major: Will prevent crawling of duplicate content URLs, saving crawl budget.
5. Implement unique page titles (Finding 8) - Major: Will improve click-through rates from search results and clarify page topics to search engines.
6. Expand or remove thin blog content (Finding 9) - Major: Will improve content quality and user engagement signals.

### P2 (this quarter)
1. Add required offers data to product JSON-LD (Finding 10) - Major: Will improve rich display in search results and potentially increase click-through rates.
2. Fix FAQPage markup to only include visible questions (Finding 11) - Minor: Will ensure structured data accuracy and potential rich result eligibility.

## Measurement plan
- **Baseline date**: 2025-06-05
- **Baseline metrics**:
  - robots.txt returns 200 (currently 503)
  - Canonical tags on all templates point to production domain (currently staging)
  - Sitemap contains only 200-status URLs (currently 214 broken)
  - No staging pages indexed in Google (currently 6)
  - Unique page titles across sample (currently 22 duplicates)
  - No thin content blog posts (currently 46)
- **Re-check trigger**: 
  - Metric: robots.txt status, canonical tag accuracy, sitemap health
  - Where: Production site and search results
  - When: 2025-07-05 (one month post-fixes)

## Monitoring checklist
| # | Check | Source/skill | Alert threshold |
|---|---|---|---|
| 1 | robots.txt returns 200 | `curl -sI` | any 4xx/5xx |
| 2 | Canonical tags point to production domain | Template validation | any staging references |
| 3 | Sitemap only has 200-status URLs | Sample verification | ≥ 1 broken URL |
| 4 | No staging pages indexed | Search (requires credentials) | any indexed staging pages |
| 5 | No new conflicting noindex directives | Header + meta scan | any conflicts |
| 6 | Redirect chains under 3 hops | Redirect mapping | any chain > 3 hops |
| 7 | Unique page titles across new pages | Extraction + uniqueness check | any duplicates |
| 8 | No new thin content blog posts | Content length check | any < 300 words |
| 9 | Product JSON-LD includes offers data | Schema validation | missing offers |
| 10 | FAQ structured data matches visible content | Markup comparison | hidden questions in schema |
