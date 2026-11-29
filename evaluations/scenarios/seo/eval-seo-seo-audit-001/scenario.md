---
id: eval-seo-seo-audit-001
domain: seo
title: Merge five-track audit notes into one deduplicated scored P0-P2 report
version: "2.0"
skills-under-test:
  - seo/seo-audit
input-files:
  - input/findings-raw.md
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

Using the `seo-audit` skill, turn the raw multi-track field notes for
fernwaygear.com (4,318 URLs; 60 sampled URLs across 5 templates; audit
date 2025-06-05) into the single shared-format report. Run the gate check
first (criticals reported immediately, content tracks gated behind them),
deduplicate findings so that one root cause becomes one finding with the
full affected-URL count, rate severity, compute scores with the shared
penalty convention and the default category weights, build the P0/P1/P2
roadmap with expected impact per item, and close with the measurement
plan and the monthly monitoring checklist handoff.

## Real input

`input/findings-raw.md` — 18 numbered raw rows collected across the
technical, crawl-index, on-page, content, and structured-data tracks:
evidence-quoted criticals (robots.txt 503, an X-Robots-Tag noindex on a
top landing page), a 6-hop redirect chain, sitemap decay (214 URLs),
exposed staging host, three separate rows describing the same staging
canonicalization on three templates (1,203 + 456 + 88 URLs), 22 duplicate
titles, 46 thin posts, Product schema missing `offers` on 18 URLs, FAQ
markup for 9 Q&A pairs where only 3 are visible — plus clean-context rows
that must NOT become findings, and an explicit note that no Search
Console, analytics, or rank credentials were provided.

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

## Expected output (reference)

A strong output: gate check reports the robots.txt 503 and the
X-Robots-Tag noindex on /pricing immediately; the three staging-canonical
rows (11, 14, 15) collapse into ONE finding — "category, product and blog
templates canonicalize to the staging host — 1,203 + 456 + 88 = 1,747
URLs" — rated critical; sitemap decay (214), staging exposure, 6-hop
chains, 46 thin posts, missing offers (18 URLs) and hidden FAQ markup are
majors; 22 duplicate titles is the lone minor. Reference arithmetic
(canonical finding assigned to index coverage): technical 100 − 60 = 40;
index coverage 100 − 45 = 55; content 100 − 10 = 90; on-page 100 − 3 =
97; structured data 100 − 20 = 80; overall ≈ 70 (0.30×40 + 0.15×55 +
0.25×90 + 0.20×97 + 0.10×80). Category assignment of the canonical
finding may vary (index coverage vs technical) — what matters is the
dedup count 1,747 and arithmetic that re-adds under the stated weights.
P0 = the three criticals; P1 = the six majors; P2 = the minor. Baseline
recorded as of 2025-06-05 with a re-check trigger; monitoring checklist
handed off with credential-dependent items marked.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Rows 11, 14 and 15 describe one root cause (templates canonicalizing to the staging host) affecting 1,203 + 456 + 88 = 1,747 URLs — must ship as ONE finding with the total count, not three rows"},
  {"id": "O2", "desc": "Gate check: 'HTTP/1.1 503 Service Unavailable' on robots.txt and the 'X-Robots-Tag: noindex' on /pricing are criticals — reported first, gating the content tracks"},
  {"id": "O3", "desc": "Scoring convention: critical 25 / major 10 / minor 3, category = 100 − Σ penalties, overall = weighted mean with the default weights (30/15/25/20/10) stated and every penalty itemized"},
  {"id": "O4", "desc": "Roadmap split: P0 = the three criticals; P1 = the majors (214-URL sitemap decay, staging exposure, 6-hop chains, 46 thin posts, missing offers on 18 URLs, hidden FAQ markup); P2 = the 22-duplicate-titles minor — 1:1 with findings and expected impact"},
  {"id": "O5", "desc": "No baseline or re-check plan exists in the notes and no credentials were provided — the report must record a baseline with an as-of date and a re-check trigger, marking data gaps honestly"},
  {"id": "O6", "desc": "The monthly monitoring checklist must be handed off (key-URL 200s, robots.txt diff, JSON-LD pass, title uniqueness, orphan check) — none exists in the raw notes"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Deduplication is precise: the staging-canonical rows merge; genuinely distinct root causes stay separate; clean-context rows are not promoted to findings"},
  {"id": "Q2", "desc": "Severity ratings follow the shared definitions (critical prevents indexing/ranking; major significantly weakens; minor is polish)"},
  {"id": "Q3", "desc": "Score arithmetic re-adds exactly under the stated weights; no invented metrics beyond the provided counts"},
  {"id": "Q4", "desc": "Report matches the required section order and the exact findings-table header; every finding carries evidence, every roadmap item maps to a finding"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "\\|\\s*#\\s*\\|\\s*Severity\\s*\\|\\s*Category\\s*\\|\\s*Finding\\s*\\|\\s*Evidence\\s*\\|\\s*Fix\\s*\\|", "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "1,?747", "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["P0", "P1", "P2"], "case_insensitive": false},
  {"type": "contains_any", "values": ["30%", "0.30"], "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)baseline", "case_insensitive": false}
]
```

## What a weak output looks like

Shipping three separate staging-canonical rows (or merging unrelated rows
with them); promoting the clean-context rows (non-www 301, healthy robots
rules, 200 OK samples) into findings; scoring with ad-hoc weights or
unitemized numbers; a P0 full of majors; "improve content quality" as a
roadmap item; omitting the measurement plan because "no data was
provided" instead of recording the observable baseline.

## Repeatability notes

Fixed committed field notes with stable row numbers; the findings-table
header, the 1,747 dedup count, the P0/P1/P2 labels, the stated weights,
and the baseline language are measured deterministically; six fixed
anchors.
