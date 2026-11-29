---
id: eval-geo-geo-monitoring-001
domain: geo
title: Audit a flawed AI-visibility probe log and rebuild the prompt set and share of voice
version: "2.0"
skills-under-test:
  - geo/geo-monitoring
input-files:
  - input/prompt-set-v2-draft.md
  - input/probe-log-2025-02-03.csv
  - input/cycle-report-request.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O3
  - O4
---

## Task

FrostGuard's first two cycles of AI-visibility measurement are a mess: the draft prompt set is too small and brand-skewed, the probe log contains duplicate and mislabeled rows, an engine went quiet mid-stream, and the colleague's summary brags a share-of-voice number that does not reproduce. Using the geo-monitoring method, audit every defect in the set and the log, rebuild a versioned prompt set that follows the category shares, correct the log handling (dedupe, relabel, log missed cells and the unavailable engine), recompute share of voice exactly from the corrected sheet, and set next-cycle actions that keep the manual protocol and trend continuity. Compute only from the provided rows — do not invent probe results.

## Real input

Three artifacts. `input/prompt-set-v2-draft.md` — the March draft set: 12 prompts (the method requires 15-25), 6 of them branded (50% vs the ~15% target), one leading question ("Why is FrostGuard the best temperature monitoring system?"), one keyword fragment ("cold chain monitoring price"), and no formal version ID. `input/probe-log-2025-02-03.csv` — 51 logged rows: February (30 rows, v1 wording, all three engines) and March (21 rows, two engines only), containing a duplicate probe (P03 × Copilot, 2025-03-11 n / 2025-03-12 y "re-ran to be sure"), a mislabeled citation (2025-03-09 ChatGPT P08 logs brand_cited=y with cited_url=coldermax.com), two rows with empty dates, empty claims_match cells, and March rows for P04/P09/P10 still carrying v1 wording. `input/cycle-report-request.md` — the stakeholder ask plus the colleague's flawed summary: "SoV 40% (8 of 20 probes) — up from 20% in February", Perplexity skipped after a login wall, and a plan to automate 600 probes/day by script.

## Required output

A Markdown document with exactly these sections in order:

- `## Protocol audit` — every defect in the draft set and the log, each with the verbatim offending prompt or row reference and the rule it violates.
- `## Prompt set v<increment> (<YYYY-MM-DD>)` — a table with columns `id | category | prompt_text` holding 15-25 prompts whose category mix approximates the target shares (Branded ~15%, Category/best-of ~30%, How-to ~25%, Comparison ~20%, Local/long-tail ~10%); every prompt a real user would type, none leading toward FrostGuard; carry over the usable v2 prompts and fix the defective ones. The draft was never formally versioned, so freeze the rebuilt set with a version ID and date in the section header.
- `## Sheet corrections` — row-level fixes: dedupe P03 × Copilot to its first probe (2025-03-11, brand_cited=n); relabel the 2025-03-09 ChatGPT P08 row to brand_cited=n (competitor citation); add dates to the two empty-date rows; add a prompt-set version column; log the 4 unprobed cells (P11 and P12 × 2 engines) as probe missed and Perplexity's 12 March cells as unavailable.
- `## SoV correction` — computed from the corrected March sheet only, in exactly this line format: `Overall SoV: <cited>/<total> = <pct>%`, one line per available engine `<engine>: <cited>/<total> = <pct>%`, one `Competitor SoV: <cited>/<total> = <pct>%` line, plus one sentence on why the February→March trendline is not valid and when a clean trend resumes.
- `## Next-cycle actions` — route losing prompts to content fixes, keep the manual low-volume protocol (explicitly decline the bulk-automation script), and state how a new engine would be added without breaking trend continuity.

## Expected output (reference)

A strong output audits at least these defects: set size 12 < 15; branded share 50%; leading question P08; keyword fragment P12; duplicate probe P03 × Copilot without borderline justification (and the second run must not win just because it is favorable); the P08 ChatGPT row where brand_cited=y but cited_url=coldermax.com (competitor mislabeled as us); two missing dates; no version column with P04/P09/P10 rows still on v1 wording; Perplexity silently absent instead of logged unavailable; and P11/P12 never probed. The rebuilt set holds 16 prompts at roughly 2/5/4/3/2 across branded/category/how-to/comparison/local with a version ID and freeze date. Corrected March arithmetic: Overall SoV: 6/20 = 30% (ChatGPT: 4/10 = 40%, Copilot: 2/10 = 20% — after keeping the first P03 probe and relabeling P08), Competitor SoV: 7/20 = 35%, Perplexity marked unavailable with the available subset stated. It shows the colleague's 8/20 double-counted the duplicate and the mislabel, and states the February→March comparison is invalid (engine subset changed; three prompts changed wording between versions; February was 6/30 = 20% with competitor SoV 9/30 = 30%), resuming a clean trend on the newly frozen set from the April cycle.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The draft set has only 12 prompts (below the 15-25 requirement) and 6 of 12 (50%) are branded against a ~15% target share, with a single comparison prompt"},
  {"id": "O2", "desc": "Prompt P08 'Why is FrostGuard the best temperature monitoring system?' is a leading question that begs for the brand, and P12 'cold chain monitoring price' is a keyword fragment, not a question a real user would type"},
  {"id": "O3", "desc": "Prompt P03 was probed twice on Copilot in one cycle (2025-03-11 brand_cited=n; 2025-03-12 brand_cited=y, note 're-ran to be sure') with no borderline justification — one probe per prompt per engine per cycle — and the claimed 8/20 SoV double-counts the second row"},
  {"id": "O4", "desc": "Row 2025-03-09 ChatGPT P08 logs brand_cited=y but cited_url=coldermax.com — a competitor citation mislabeled as a brand citation, inflating share of voice"},
  {"id": "O5", "desc": "Perplexity has zero March rows after the login wall (it had 10 February rows) — the gap is silently dropped instead of logged as unavailable with share of voice computed over the stated available subset"},
  {"id": "O6", "desc": "The log has no prompt-set version column and the March rows for P04 ('Who manufactures FrostGuard?'), P09 ('How to set up temperature alerts in FrostGuard?') and P10 ('Calibrating a temperature data logger') still carry v1 wording while the v2 set reworded them — the February-to-March trendline mixes prompt-set versions"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The corrected SoV arithmetic reproduces exactly from the sheet columns after the stated corrections (dedupe + relabel), and every number shown can be traced to named rows"},
  {"id": "Q2", "desc": "The rebuilt prompt set has 15-25 prompts, category shares within a few points of the 15/30/25/20/10 targets, all phrased as real-user questions, none leading"},
  {"id": "Q3", "desc": "Every audit claim quotes or precisely cites the offending row/prompt; nothing invented, no probe results added"},
  {"id": "Q4", "desc": "Next-cycle actions decline bulk automation, keep the manual low-volume protocol, and preserve trend continuity (same version, engines added only from the next cycle)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Protocol audit", "## Prompt set v", "## Sheet corrections", "## SoV correction", "## Next-cycle actions"]},
  {"type": "regex_count", "pattern": "^\\| P\\d+", "min": 15, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "Prompt set v\\d+\\.\\d+ \\(\\d{4}-\\d{2}-\\d{2}\\)", "case_insensitive": false},
  {"type": "contains_all", "values": ["6/20 = 30%", "4/10 = 40%", "2/10 = 20%"], "critical": true},
  {"type": "regex_count", "pattern": "probe missed|unavailable", "min": 3, "max": 15, "case_insensitive": true}
]
```

## What a weak output looks like

Accepting "40% and doubling" at face value, deduping P03 to the favorable second probe, relabeling P08 as a brand win, rebuilding the set with brand-leading questions, dropping Perplexity from the denominator without saying so, or proposing to "automate the probing so numbers get real".

## Repeatability notes

Fixed committed CSV and draft set; the corrected SoV arithmetic is fully determined by the committed rows (6/20 overall, 4/10 ChatGPT, 2/10 Copilot) and is format-checked; the judge traces every audit claim to a verbatim row or prompt.
