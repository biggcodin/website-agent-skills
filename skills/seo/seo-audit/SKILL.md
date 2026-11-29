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
