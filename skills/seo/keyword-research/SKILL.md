---
name: keyword-research
description: >-
  Builds a keyword map for a site: intent classification (informational,
  navigational, commercial, transactional), keyword clustering into
  page-level targets, difficulty estimation heuristics, SERP feature
  analysis, keyword-to-page mapping, and cannibalization detection. Use
  when planning new pages or a content calendar, choosing page targets, or
  diagnosing pages that compete with each other for the same queries.
license: MIT
metadata:
  domain: seo
  version: "1.1.0"
  author: website-agent-skills
  tags: keyword-research, search-intent, keyword-clustering, serp-features, cannibalization, keyword-mapping, map-audit
  related: on-page-seo, content-optimization, seo-audit
---

# Keyword Research and Mapping

Turn a topic space into an intent-classified, clustered keyword map where
one URL owns one primary cluster — and detect where the site currently
competes with itself. No third-party rank-tracker APIs assumed.

## When to use

- Planning new pages, a content calendar, or a site section.
- Deciding which existing URL should target a query set.
- Two or more pages appear in results for the same query (cannibalization).

## When not to use

- Rewriting a page to match an assigned query → `content-optimization`.
- Technical causes of rank loss → `technical-seo`.
- Answer/snippet formatting of an already-targeted query → `aeo-content`,
  `featured-snippets`.

## Prerequisites

- Seed topics and the site's URL list.
- Search Console query export (Performance → Queries, 3–16 months) **if the
  user provides it**; on-site search logs if available.
- Permission to inspect SERPs manually in a browser. Do not bulk-scrape
  SERPs or buy third-party data without the user's say-so.

## Procedure

1. **Collect query candidates** from every available source:
   - Search Console export: list queries with impressions but average
     position > 10 ("striking distance"): 
     `awk -F, 'NR>1 && $3+0 > 10 {print $1}' queries.csv | sort -u`
   - On-site search logs and support tickets (real user language).
   - Competitor heading topics:
     `curl -s https://competitor.com/topic-page | grep -oE '<h[23][^>]*>[^<]*'`
   - Your own inventory: product/feature/category names, modifiers.
2. **Expand** the seed list with a modifier matrix: intent words (how, what,
   best, vs, buy, near me, pricing, alternatives, tutorial, checklist,
   examples) × topics × qualifiers (audience, year, region). Target 50–300
   candidate queries.
3. **Classify intent** — assign exactly one primary intent per query:

   | Intent | User goal | Query signals | Typical SERP shape |
   |---|---|---|---|
   | Informational | learn | how, what, why, guide, tutorial, "vs" | snippets, People-Also-Ask, video |
   | Navigational | reach a destination | brand/product names | sitelinks, brand home first |
   | Commercial | compare before deciding | best, top, review, alternatives, comparison | review results, comparison content, ads |
   | Transactional | act now | buy, price, discount, near me, download, sign up | shopping/ads, map pack, product pages |

4. **Cluster** by single-page answerability: two queries belong in one
   cluster when one page would answer both equally well (same intent, same
   subject). Name each cluster with its head query. Merge long-tail variants
   (plural/synonym/word-order) into their head cluster [best practice].
5. **Estimate difficulty** (1 = easy, 5 = hard — explicit heuristics, not
   measured authority scores):
   - +2 if top-10 titles exactly match the head query and brands dominate.
   - +1 if 3+ SERP features sit above the organic results (click squeeze).
   - +1 if results demand sustained freshness you cannot supply.
   - −1 if the top results are forums or loosely targeted pages.
6. **Record SERP features** per cluster head query (manual browser check):
   featured snippet, PAA, local pack, video, shopping, knowledge panel.
   Features dictate content format and are winnable surfaces — see
   `featured-snippets` for targeting method. A cluster whose head query
   shows a featured snippet joins the snippet-target list explicitly;
   striking-distance queries (position > 10 with impressions in the
   Search Console export) get flagged as priority — already indexed and
   closest to page one, they route before harder new targets.
7. **Map clusters to pages** — the deliverable:

   | Cluster | Head query | Intent | Difficulty | Target URL (existing/new) | Format decision |
   |---|---|---|---|---|---|

   Rules: exactly one primary cluster per URL; one URL per cluster;
   transactional clusters map to product/category pages, informational to
   guides; a difficulty-5 cluster maps to a new pillar page only with a
   supporting subcluster plan. When a cluster moves off an existing URL,
   cite that URL's current impressions/position from the export and state
   the cross-link between the old and new page. For every existing URL
   kept on a cluster, run the SERP-format match check: compare the
   cluster's dominant SERP composition (from the manual check in step 6)
   with the URL's current format — a product page held against an
   8-of-10 care-guide SERP is an intent/format mismatch; the fix is a
   separate informational page cross-linked from the product page, never
   polishing the mismatched URL into a shape the SERP does not reward.
8. **Detect cannibalization** from the Search Console export: group rows by
   query; flag any query where two+ URLs of the site both earned impressions
   — that is the only thing the conflicts table lists. A single URL ranking
   for a query whose intent mismatches the page is a map decision (step 7),
   not a conflict row. For each conflict: cite each competing URL's
   impressions/position, pick the winner (higher impressions/position,
   stronger match to the cluster map), then either `301`/consolidate the
   loser, or re-angle it to a distinct cluster — and re-point its internal
   anchors to the winner.
9. **Audit an inherited keyword map** (mandatory when handed an existing
   map + export). Emit a numbered defect list quoting the offending rows:
   - Any URL carrying two unrelated primary clusters ("hub pages"
     accumulating impressions for unconnected topics) — split or re-angle
     one cluster with anchors re-pointed.
   - Any cluster whose assigned URL fails the SERP-format match check.
   - Cannibalization pairs the map missed (step 8 method).
   - Striking-distance queries with no priority flag; difficulty-5
     pillars without a supporting subcluster plan.
   - Clusters whose head query's SERP features were never recorded.
10. Store the map with a date; it is the input contract for `on-page-seo` and
   `content-optimization`.

## Decision guidance

| Situation | Action |
|---|---|
| Two URLs share a primary cluster | Consolidate or re-angle one (step 8) |
| No existing page fits a cluster | New page, or a section on the nearest hub |
| Page is transactional but cluster is informational | Create separate informational page; cross-link |
| Difficulty 5, no authority in the area | Target a difficulty 1–2 subcluster first, build up |
| Query shows a featured snippet and fits our content | Add cluster to snippet-target list |
| Intent ambiguous across SERPs | Mark "mixed", optimize for the dominant SERP format |

## Verification

- Every cluster in the map has exactly one target URL; no URL carries two
  primary clusters.
- Every re-mapping and conflict resolution cites impressions/positions
  from the provided export; no invented volumes or rankings.
- Re-run the cannibalization query grouping after consolidation: one URL per
  conflicting query.
- Spot-check 5 clusters against live SERPs: intent labels match what ranks.

## Failure handling

- No Search Console access: build the map from seeds, site search logs, and
  manual SERP inspection; label volume/position columns "unknown".
- Ambiguous intent for a head query: inspect 5–10 SERP results manually and
  adopt the dominant result type; note the residual uncertainty.
- Candidate list too small (< 20): ask the user for sales/support language
  and competitor URLs before proceeding.

## Limitations

- No search-volume data without third-party tools or Search Console — use
  impressions as the proxy or state "unknown".
- Difficulty scores are ordinal heuristics for prioritization, never
  predictors.
- SERPs are volatile: re-verify clusters and features quarterly.

## Completion criteria

- [ ] ≥ 50 candidate queries collected from ≥ 2 independent sources
- [ ] Every query has one intent label; every cluster has a head query
- [ ] Difficulty and SERP features recorded per cluster
- [ ] Cluster→URL map complete with format decisions
- [ ] Cannibalization conflicts resolved or scheduled
- [ ] Map delivered in the report format of seo-standards.md

## Method provenance

Striking-distance routing, SERP-format match check and featured-snippet
cluster routing re-expressed from AgriciDaniel/claude-seo
(`skills/seo-cluster`, MIT, commit 5d7d85e); all wording original.
