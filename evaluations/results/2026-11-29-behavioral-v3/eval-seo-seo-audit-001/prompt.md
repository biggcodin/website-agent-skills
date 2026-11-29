# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/seo-audit
```markdown
---
name: seo-audit
description: >-
  Orchestrates a full SEO audit combining technical, crawl/index, on-page,
  content, and structured-data checks into one prioritized report with a
  0-100 score, severity-rated findings, P0/P1/P2 roadmap, and measurement
  plan. Use for first-time audits, quarterly reviews, pre-migration
  baselines, or monthly monitoring cycles on an established site.
license: MIT
metadata:
  domain: seo
  version: "1.0.0"
  author: website-agent-skills
  tags: seo-audit, full-audit, prioritization, scoring, monitoring, reporting
  related: technical-seo, crawl-index-management, on-page-seo, content-optimization, structured-data
---

# SEO Audit (Full Orchestration)

Run every SEO track once, merge the findings into one severity-ranked,
scored report in the shared format, and leave behind a monthly monitoring
checklist. This skill coordinates neighbor skills — it does not replace
them.

## When to use

- First full audit of a site; quarterly or pre-migration baseline.
- "Give me everything that's wrong with our SEO, prioritized."
- Setting up a recurring monitoring cycle.

## When not to use

- A single suspected cause (indexing bug, one page) → the specific skill.
- AI-search or answer-surface assessment → `geo-foundations` /
  `aeo-content` tracks, which this audit can *include* when the user asks
  for full-surface review.

## Prerequisites

- Target domain(s), environment map, and top 20 landing pages.
- 20–50 URLs sampled across templates (or acceptance of a smaller sample).
- Credentials only if the user provides: Search Console, analytics, rank
  data. Ask once at scope confirmation; never assume.

## Procedure

1. **Scope and baseline** (write these down before touching anything):
   - Goals, site size, template list, sample URL set.
   - Baseline metrics: organic sessions, indexed-page counts, key-query
     positions, CWV field data (thresholds per
     [core-web-vitals-thresholds.md](../../../references/core-web-vitals-thresholds.md)).
2. **Gate check — run `technical-seo` first.** Crawl/index defects mask
   everything else; fix-or-log criticals before scoring content tracks.
3. **Run the tracks in order**, collecting findings with evidence:
   - `crawl-index-management`: exclusion policy, sitemap quality, orphans.
   - `structured-data`: JSON-LD validity, required properties per template.
   - `on-page-seo`: titles/descriptions/headings/images/anchors on the
     sample + top landing pages.
   - `content-optimization`: intent match, gaps, thin content on the same
     sample.
4. **Deduplicate findings.** One root cause = one finding with the full
   affected-URL count (e.g., "template X self-canonicals to parameterized
   URL — 1,240 URLs"), not 1,240 rows. The same mechanism hitting several
   templates or sections is still ONE root cause: merge the rows, cite
   each source row, and state the summed URL scope of all affected
   sections — never split one mechanism into per-section findings.
5. **Score** per the convention in
   [seo-standards.md](../../../standards/seo-standards.md):
   `Category = 100 − Σ(penalties)`; critical 25 / major 10 / minor 3.
   Default category weights (state and justify any deviation in the report):
   technical 30%, index coverage 15%, content 25%, on-page 20%,
   structured data 10%. Overall = weighted mean. Every score decomposes
   into itemized penalties.
6. **Build the roadmap**:
   - **P0 (this week)**: criticals — things preventing indexing/ranking.
   - **P1 (this month)**: majors — things materially weakening the surface.
   - **P2 (this quarter)**: minors and systematic polish.
   - Each item: expected impact + owner-relevant evidence, not vague "improve SEO".
7. **Measurement plan**: per shared standard — baseline captured (metrics +
   date), re-check trigger (metric, where, when).
8. **Hand off the monthly monitoring checklist** (below) as the recurring
   artifact.

## Report format

Exactly the shared format (scope, scores with itemized penalties, findings
table `# | Severity | Category | Finding | Evidence | Fix`, roadmap,
measurement plan) — see [seo-standards.md](../../../standards/seo-standards.md).
Do not invent a second format.

## Monthly monitoring checklist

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

## Decision guidance

| Situation | Action |
|---|---|
| Criticals found in gate check | Report them immediately; schedule content tracks after |
| Site too large for full sample | Stratify 20–50 URLs; label extrapolated findings |
| No credentials provided | Audit observable evidence only; mark data gaps explicitly |
| GEO/AEO in scope | Add `geo-foundations` + `aeo-content` tracks to step 3 |
| Time-boxed request | Run gate check + scoring, defer deep content pass, say so |

## Verification

- Every finding cites command output or fetched evidence (URL + line/tag).
- Score arithmetic re-adds: Σ penalties × weights reproduces the overall.
- Report matches the shared format field-for-field.
- Roadmap items map 1:1 to findings — no orphan recommendations.

## Failure handling

- Track skill fails mid-run (e.g., fetch errors): record partial coverage,
  continue with remaining tracks, mark the gap in scope.
- Contradictory findings between tracks: treat the stricter evidence as
  authoritative and note the discrepancy.
- User expects rankings/traffic numbers without data access: state plainly
  that those inputs are unavailable; do not estimate them.

## Limitations

- Sample-based: a template not in the sample may hide defects (mitigate by
  covering every template).
- Without credentials, impact estimates rely on observable evidence only.
- A single audit is a snapshot; trends need the monitoring cycle.

## Completion criteria

- [ ] All five tracks executed (or explicitly deferred with reason)
- [ ] Findings deduplicated, evidence-cited, severity-rated
- [ ] Scores computed with stated weights and itemized penalties
- [ ] P0/P1/P2 roadmap with expected impact delivered
- [ ] Measurement plan with baseline and re-check dates recorded
- [ ] Monthly monitoring checklist handed off

```

## Task
Using the `seo-audit` skill, turn the raw multi-track field notes for
fernwaygear.com (4,318 URLs; 60 sampled URLs across 5 templates; audit
date 2025-06-05) into the single shared-format report. Run the gate check
first (criticals reported immediately, content tracks gated behind them),
deduplicate findings so that one root cause becomes one finding with the
full affected-URL count, rate severity, compute scores with the shared
penalty convention and the default category weights, build the P0/P1/P2
roadmap with expected impact per item, and close with the measurement
plan and the monthly monitoring checklist handoff.

## Input

### File: input/findings-raw.md
```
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

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Scope and gate check` — site, sample, tracks run; the gate-check
   criticals called out first, before any content-track finding.
2. `## Findings` — one deduplicated table with the exact header
   `| # | Severity | Category | Finding | Evidence | Fix |`; each row
   cites the raw evidence (row number + the quoted output line); one root
   cause = one row with the full affected-URL count; clean-context rows
   excluded.
3. `## Scores` — per category: itemized penalties (critical 25 / major 10
   / minor 3), category = 100 − Σ penalties, then the overall as the
   weighted mean using the default weights (technical 30%, index coverage
   15%, content 25%, on-page 20%, structured data 10%), weights stated;
   arithmetic must re-add.
4. `## Roadmap` — P0 (this week), P1 (this month), P2 (this quarter);
   every item tied to a finding with expected impact — no "improve SEO"
   filler.
5. `## Measurement plan` — baseline (metrics + as-of date) and a re-check
   trigger (metric, where, when) per the shared standard.
6. `## Monitoring checklist` — the monthly handoff: recurring checks with
   alert thresholds (key-URL 200s, robots.txt diff, JSON-LD pass, title
   uniqueness, orphans), noting which need credentials that were never
   provided.

