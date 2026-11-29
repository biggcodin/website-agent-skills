# SEO / GEO / AEO Standards

Shared measurement, tooling, and reporting baseline for search optimization
skills (SEO), generative-engine optimization skills (GEO), and answer-engine
optimization skills (AEO).

## Shared principles

1. **Serve users and honest publishers.** All recommendations must comply with
   search engine spam policies (Google, Bing) and robot exclusion rules. No
   cloaking, link schemes, scraped content, or fake authorship.
2. **Evidence over folklore.** Recommendations cite observable data (page
   source, rendered DOM, response headers, Search Console data, crawl results)
   — not myths. Distinguish confirmed behavior from best-practice hypothesis.
3. **One page, many surfaces.** Modern content competes on four surfaces:
   classic ranking (SEO), AI-generated answers with citations (GEO), instant
   answers/featured results (AEO), and social/discovery feeds. Optimize
   deliberately for the target surface.
4. **Measure before and after.** No optimization task closes without a
   baseline and a re-measurement plan.

## Tooling baseline

Available without credentials (use curl or a fetch tool):
- Raw HTML: `curl -s <url>` — check status codes, redirect chains, meta tags.
- Rendered DOM when a JS-rendering browser tool is available — JS-only
  content is invisible to many crawlers.
- Response headers: X-Robots-Tag, canonical hints, cache headers.
- `robots.txt` and sitemap XML directly.
- Structured data validation via schema.org markup inspection (Rich Results
  Test logic: required + recommended properties per type).

With credentials (ask user; never assume access):
- Google Search Console (performance, coverage, Core Web Vitals).
- Bing Webmaster Tools. Analytics of the user's choice.

**Never** hit third-party sites aggressively: no bulk parallel hammering, no
login bypass, no purchasing of SERP data without permission.

## Scoring conventions

Use 0–100 subscores with weighted categories; every score decomposes into
findings so the number is never unexplained:

```
Category score = 100 − Σ(issue penalties)
Penalty per issue = severity weight (critical 25 / major 10 / minor 3)
Overall = weighted mean of categories (weights stated in the report)
```

## Reporting format (all SEO/GEO/AEO skills)

```
## Audit: <target> (<date>)
- Scope: URLs/pages analyzed, tooling used, credentials used
- Score: overall + per-category with penalties itemized
### Findings
| # | Severity | Category | Finding | Evidence (exact location) | Fix |
### Priority roadmap
- P0 (this week): ... — expected impact
- P1 (this month): ...
- P2 (quarter): ...
### Measurement plan
- Baseline captured: (metrics + date)
- Re-check: (metric, where, when)
```

## Severity definitions

- **Critical** — prevents indexing/ranking/citation outright (noindex by
  accident, broken canonical, robots.txt blocking content, unrenderable
  content, schema errors).
- **Major** — significantly weakens the surface (thin content, missing
  answer formatting, slow LCP, absent entities).
- **Minor** — incremental polish (heading order, image alt quality, link
  anchor diversity).

## Cross-skill routing

- Crawl/index/technical infrastructure → `technical-seo`, `crawl-index-management`
- On-page content and keywords → `on-page-seo`, `keyword-research`, `content-optimization`
- Schema.org → `structured-data`, `aeo-structured-data`
- AI search visibility → `geo-*` skills
- Answers and snippets → `aeo-content`, `featured-snippets`
- Full-surface review → `seo-audit` plus the GEO/AEO skills as needed
