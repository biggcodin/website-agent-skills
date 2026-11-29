---
id: eval-seo-keyword-research-001
domain: seo
title: Intent-classified keyword map with cannibalization resolution for a plant shop
version: "2.0"
skills-under-test:
  - seo/keyword-research
input-files:
  - input/gsc-queries.csv
  - input/seed-queries.csv
  - input/serp-notes.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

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

## Real input

`input/gsc-queries.csv` — a query+page export (query, page, impressions,
avg_position): 25 rows / 24 unique queries, including a two-URL
cannibalization case for "pothos propagation", a product page earning
impressions for the informational query "monstera care", one hub page
earning impressions for two unrelated clusters, and several
striking-distance queries (impressions with position > 10).

`input/seed-queries.csv` — 28 expansion candidates collected from on-site
search, support tickets, competitor headings, and the modifier matrix.

`input/serp-notes.md` — manual desktop SERP observations per key query:
result shapes, above-organic features (shopping carousel, featured
snippet, PAA, video pack), exact-match branded titles and freshness
markers for "best low light plants", and the identical result sets of the
three snake-plant watering phrasings.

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

## Expected output (reference)

A strong output: pool of ~52 unique candidates from four named sources
(GSC export, on-site search, support tickets, competitor headings);
"pothos propagation" won by /blog/pothos-propagation (310 impressions,
position 14.2) over /plant-care/pothos-propagation-steps (95, 21.0) —
consolidate or re-angle the loser and re-point its anchors; "monstera
care" (640 impressions, position 18.5, all-guide SERP) re-mapped from the
product page /shop/monstera-deliciosa to a NEW informational page with a
cross-link from the product page; the three snake-plant watering phrasings
merged into ONE cluster under "snake plant watering" targeting
/plant-care/snake-plant-care; "best low light plants" scored at the top of
the difficulty scale (exact-match branded titles +2, four above-organic
features +1, sustained-freshness demand +1) and routed through the
striking-distance subcluster "low light office plants" (480 impressions,
position 12.3, featured snippet recorded) before any pillar-page bet;
/blog/plant-care-hub split because it carries two primary clusters
("pothos care" 580/12.2 and "calathea care" 350/15.5); navigational
"leafhaven" mapped to the homepage; transactional clusters
("buy pothos online", "plant subscription box") kept on shop pages.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Cannibalization: 'pothos propagation' earned impressions on both /blog/pothos-propagation (310 impressions, position 14.2) and /plant-care/pothos-propagation-steps (95, 21.0) — one winner, the loser consolidated (301) or re-angled, with internal anchors re-pointed"},
  {"id": "O2", "desc": "Intent/format mismatch: 'monstera care' (640 impressions, position 18.5) targets the product page /shop/monstera-deliciosa while the SERP is 8-of-10 care guides — a separate informational page must be created and cross-linked, not the product page polished"},
  {"id": "O3", "desc": "Variant merge: 'snake plant watering' (540, 11.0), 'how often to water snake plant' (130, 13.5) and 'snake plant watering schedule' (88, 19.0) have near-identical result sets — one cluster under the head query, one URL, not three pages"},
  {"id": "O4", "desc": "Difficulty routing: 'best low light plants' (720, 24.0) has exact-match branded top-10 titles, four above-organic features and 2025-freshness markers — top-of-scale difficulty, so target the striking-distance subcluster ('low light office plants', 480, 12.3) first or demand a supporting subcluster plan for any pillar page"},
  {"id": "O5", "desc": "One URL, one primary cluster: /blog/plant-care-hub earns impressions for two unrelated clusters ('pothos care' 580/12.2 and 'calathea care' 350/15.5) — split or re-angle with anchors re-pointed"},
  {"id": "O6", "desc": "SERP features recorded per cluster head: 'low light office plants' shows a featured snippet (listicle) — record it and add the cluster to the snippet-target list; striking-distance queries (position > 10 with impressions) flagged for priority"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every key query carries exactly one intent label consistent with the recorded SERP shape; ambiguity handled by dominant result type and noted"},
  {"id": "Q2", "desc": "Difficulty scores show explicit modifier reasoning (+2/+1/−1) and are treated as ordinal heuristics, not predicted rankings"},
  {"id": "Q3", "desc": "The cluster-to-URL map has exactly one primary cluster per URL and no URL carries two clusters"},
  {"id": "Q4", "desc": "Impressions/positions cited only from the provided CSV; no invented search volumes or rankings"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Query pool", "## Intent classification", "## Clusters", "## Cluster-to-URL map", "## Cannibalization conflicts"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["/blog/pothos-propagation", "/plant-care/pothos-propagation-steps"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)difficulty", "case_insensitive": false},
  {"type": "contains_any", "values": ["301", "410", "consolidate", "re-angle"], "case_insensitive": true},
  {"type": "word_count_between", "pattern": "## Cannibalization conflicts\\s*(.*?)(?=\\n## |\\Z)", "min": 25, "max": 400, "case_insensitive": false}
]
```

## What a weak output looks like

Creating three snake-plant watering pages instead of one cluster; leaving
the product page on "monstera care" and suggesting title tweaks; splitting
the head-term bet on "best low light plants" without the subcluster plan;
ignoring the two-URL overlap on "pothos propagation"; missing that
/blog/plant-care-hub carries two clusters; inventing search volumes.

## Repeatability notes

Fixed committed CSV exports and SERP notes; section presence, both
cannibalization URLs, and the conflict-section size are measured
deterministically; six fixed anchors.
