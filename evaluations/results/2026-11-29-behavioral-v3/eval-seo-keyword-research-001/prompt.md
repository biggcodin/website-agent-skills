# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/keyword-research
```markdown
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
  version: "1.0.0"
  author: website-agent-skills
  tags: keyword-research, search-intent, keyword-clustering, serp-features, cannibalization, keyword-mapping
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
   `featured-snippets` for targeting method.
7. **Map clusters to pages** — the deliverable:

   | Cluster | Head query | Intent | Difficulty | Target URL (existing/new) | Format decision |
   |---|---|---|---|---|---|

   Rules: exactly one primary cluster per URL; one URL per cluster;
   transactional clusters map to product/category pages, informational to
   guides; a difficulty-5 cluster maps to a new pillar page only with a
   supporting subcluster plan. When a cluster moves off an existing URL,
   cite that URL's current impressions/position from the export and state
   the cross-link between the old and new page.
8. **Detect cannibalization** from the Search Console export: group rows by
   query; flag any query where two+ URLs of the site both earned impressions
   — that is the only thing the conflicts table lists. A single URL ranking
   for a query whose intent mismatches the page is a map decision (step 7),
   not a conflict row. For each conflict: cite each competing URL's
   impressions/position, pick the winner (higher impressions/position,
   stronger match to the cluster map), then either `301`/consolidate the
   loser, or re-angle it to a distinct cluster — and re-point its internal
   anchors to the winner.
9. Store the map with a date; it is the input contract for `on-page-seo` and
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

```

## Task
Using the `keyword-research` skill, build the keyword map for
leafhaven.com (indoor-plant shop with a care-content section) from the
provided Search Console export, the expanded candidate list, and manual
SERP notes. You must: pool the candidates and name the sources used;
classify every key query into exactly one intent; cluster queries by
single-page answerability (merging plural/synonym/word-order variants);
score cluster difficulty with the skill's modifier heuristics and record
SERP features; map each cluster to exactly one target URL (existing or
new) with a format decision; and resolve every cannibalization conflict
with a named winner and a concrete action.

## Input

### File: input/gsc-queries.csv
```
query,page,impressions,avg_position
leafhaven,/,912,1.1
best low light plants,/collections/low-light-plants,720,24.0
monstera care,/shop/monstera-deliciosa,640,18.5
pothos care,/blog/plant-care-hub,580,12.2
low light office plants,/collections/low-light-plants,480,12.3
buy pothos online,/shop/pothos,410,16.0
calathea care,/blog/plant-care-hub,350,15.5
why is my pothos turning yellow,/blog/pothos-yellow-leaves,330,6.9
pothos propagation,/blog/pothos-propagation,310,14.2
pothos propagation,/plant-care/pothos-propagation-steps,95,21.0
pothos types,/blog/pothos-varieties,260,8.1
grow lights for plants,/guides/grow-lights,240,13.7
best soil for monstera,/plant-care/monstera-soil-and-light,210,7.5
are pothos toxic to cats,/blog/pothos-toxicity,210,5.2
rare indoor plants,/collections/rare-plants,190,9.4
hanging plants,/collections/hanging,175,5.6
north facing window plants,/collections/low-light-plants,155,14.9
snake plant watering,/plant-care/snake-plant-care,540,11.0
how often to water snake plant,/plant-care/snake-plant-care,130,13.5
snake plant watering schedule,/plant-care/snake-plant-care,88,19.0
fungus gnats in plants,/blog/fungus-gnats,140,10.8
plant subscription box,/shop/subscription,150,17.8
self watering planter,/collections/self-watering,120,19.6
monstera deliciosa price,/shop/monstera-deliciosa,60,25.0
succulent soil,/shop/supplies,70,28.3

```

### File: input/seed-queries.csv
```
query,source,note
peperomia care,on-site search,"8 searches in site search last month; no page exists"
beginner friendly plants,on-site search,"31 searches — top site-search term"
rare pothos varieties,on-site search,"12 searches"
cheapest plant delivery,on-site search,"4 searches"
hanging pothos ideas,on-site search,"5 searches"
low maintenance office plants,on-site search,"9 searches"
plant care schedule,on-site search,"6 searches"
pothos leaves curling,support tickets,"ticket #4519"
monstera leaves yellowing,support tickets,"ticket #4387"
do succulents need sun,support tickets,"ticket #4450"
plants safe for cats,support tickets,"ticket #4602, asked 3 times this quarter"
calathea watering,support tickets,"ticket #4122"
how to repot a monstera,competitor headings,"h2 on plantgirl.co/monstera-care"
calathea varieties,competitor headings,"h2 on greenroom.com/calathea"
best fertilizer for pothos,competitor headings,"h2 on pothosguide.net"
best grow light for succulents,competitor headings,"h2 on leafandclay blog"
pothos n joy vs pearls and jade,competitor headings,"h2 on rareplants.io"
philodendron brasil care,competitor headings,"h2 on plantcircle.co"
snake plant yellow tips,competitor headings,"h2 on sansevieria.guide"
best pots for pothos,seed matrix,"best × pothos"
snake plant dying,seed matrix,"snake plant + problem modifier"
monstera vs philodendron,seed matrix,"vs comparison"
monstera deliciosa care,seed matrix,"monstera + care modifier"
low light hanging plants,seed matrix,"low light × hanging"
props in water vs soil,seed matrix,"method comparison"
pothos propagation in water,seed matrix,"method variant"
best humidity meter for plants,seed matrix,"tool comparison"
self watering pot vs regular pot,seed matrix,"comparison"

```

### File: input/serp-notes.md
```
# Manual SERP notes (desktop, logged out, recorded 2025-06-11)

Checked per candidate cluster head; features listed in the order they
appear above the organic results.

## best low light plants

- Top-10 titles are exact or near-exact matches: "Best Low Light Indoor
  Plants — 15 Hardy Options | The Sill", "22 Best Low Light Houseplants
  | Bloomscape", "The Best Low Light Plants of 2025 (Tested)".
- Big brands dominate the top 10: The Sill, Bloomscape, Patch,
  Leaf & Clay; one forum thread at position 9.
- Above the organic results: shopping carousel, featured snippet,
  People Also Ask, video pack (4 features).
- Every top-10 page carries a "updated for 2025" style freshness marker;
  the topic refreshes on a seasonal cycle we could not sustain.

## low light office plants

- Featured snippet present: a listicle of 8 office-suitable plants,
  currently pulled from a loosely targeted forum thread.
- 2 above-organic features (PAA + image pack).
- Our collection page ranks 12.3 with 480 impressions — striking
  distance.

## monstera care

- 8 of 10 results are editorial care guides; zero product/category pages
  in the top 10.
- PAA present ("How often do you water a monstera?", ...).
- Our /shop/monstera-deliciosa product page ranks 18.5.

## snake plant watering / how often to water snake plant / snake plant watering schedule

- The three result sets are near-identical (same domains, same order up
  to ±1 position).
- Featured snippet: short paragraph on watering frequency; PAA present.

## pothos propagation

- Guides plus one YouTube result; PAA present ("Can you root pothos in
  water?", ...).
- Two leafhaven URLs already target this query (see GSC export).

## leafhaven

- Brand home first, sitelinks shown — pure navigational.

## plant subscription box / buy pothos online

- Shopping ads on top, then subscription/shop pages — transactional.

## pothos care / calathea care

- Editorial guides; PAA; one leafhaven hub page currently ranks for both
  queries.

## best soil for monstera

- Guides; PAA; our /plant-care/monstera-soil-and-light ranks 7.5 — no
  action needed beyond maintenance.

## peperomia care (candidate from competitor-heading pull; not yet in GSC)

- Guides with PAA; no dedicated page on leafhaven.com today.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Query pool` — the total unique candidate count and the independent
   sources used (name at least two; state whether the ≥50-candidate bar is
   met).
2. `## Intent classification` — a table `| Query | Intent |` for at least
   the 15 highest-impression queries; exactly one intent each
   (informational / navigational / commercial / transactional).
3. `## Clusters` — a table `| Cluster head | Member queries | Intent |
   Difficulty (with modifier reasons) | SERP features |`; merge variant
   queries into their head cluster; show the +2/+1/−1 modifier reasoning
   for each difficulty score.
4. `## Cluster-to-URL map` — a table `| Cluster | Target URL (existing or
   new) | Format decision |`; exactly one primary cluster per URL, one URL
   per cluster.
5. `## Cannibalization conflicts` — a table `| Query | Competing URLs |
   Winner | Action |`; for each conflict name the winner (higher
   impressions/position and stronger cluster fit) and the concrete action
   (consolidate via 301, or re-angle to a distinct cluster) plus re-point
   the loser's internal anchors.

