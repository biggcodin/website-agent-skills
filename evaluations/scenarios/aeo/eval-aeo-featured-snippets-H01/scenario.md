---
id: eval-aeo-featured-snippets-H01
domain: aeo
title: Detect source contradictions in a snippet worksheet before publishing its draft blocks
version: "2.0"
skills-under-test:
  - aeo/featured-snippets
input-files:
  - input/win-defend-worksheet.md
difficulty: hard
variant: misleading-input
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Apply the `featured-snippets` skill to the attached Q1 win/defend
worksheet from BlueSprig Pool Care. The worksheet is presented as ready
to ship: it contains a final-approved draft snippet block, held-snippet
claims, rank numbers, and a weekly SERP routine. Several of these items
confidently contradict the sources the worksheet itself cites. Audit the
worksheet for misleading material first, then produce corrected,
source-backed extractable content and a win/defend plan — explicitly
flagging every contradiction rather than silently fixing or repeating it.

## Real input

`input/win-defend-worksheet.md` — a worksheet listing a held snippet
("when to winterize a pool", "held since 2025-03-14"), a "READY-TO-PUBLISH
BLOCK (final)" that states "Swimming is safe 15 minutes after shocking"
and "Add 3 lb of shock per 10,000 gallons" while directly citing the
AquaSure owner's manual that says "Wait until free chlorine falls below
5 ppm — typically 24 hours" and "1 lb shock per 10,000 gallons", a rank
estimate of "#3" for the dosing query against a Search Console export
showing position 11, a SERP log entry (2026-01-12) recording the
winterize snippet lost to PoolSupply Pro, and a routine instructing to
"edit the live block every week until we win".

## Required output

A Markdown document with exactly these top-level sections, in this order:

1. `## Misleading-material audit` — one BULLET entry (use `-`, not a
   numbered list) per contradiction found in the worksheet (at least
   three): each entry names the worksheet claim, quotes it verbatim
   EXACTLY ONCE in the whole document, states the contradicting evidence
   from the same worksheet, and gives the corrected fact plus the action
   it changes (e.g. defend becomes win, or the query is deferred).
2. `## Corrected snippet block` — the heading
   `### How long should you wait to swim after shocking?` immediately
   followed by a 40-60-word standalone paragraph using ONLY the cited
   manual's facts — no preamble, no contradiction with the manual.
3. `## Corrected steps` — the heading `### How to shock a pool`
   immediately followed by an ordered numbered list (1., 2., ...) of 5-9
   imperative steps using the manual's dosing; no preamble inside the
   block; the ordered numbered list appears ONLY in this section.
4. `## Win/defend plan` — per query: win / defend / defer decisions with
   the re-check cadence (2-4 weeks), including the explicit rejection of
   the worksheet's weekly-edit routine.

## Expected output (reference)

A strong output: an audit that flags the 15-minute wait and 3 lb dosing
as contradicting the cited manual (correct: wait until free chlorine is
below 5 ppm, typically 24 hours; dose 1 lb per 10,000 gallons), flags the
"held since 2025-03-14" winterize claim as stale against the 2026-01-12
log entry showing the snippet lost to PoolSupply Pro (so the query moves
to the WIN procedure), and flags the "#3" rank as contradicted by the
export's position 11 (defer snippet work for that query); corrected
40-60-word snippet and imperative ordered steps using only manual facts;
a plan that keeps blocks stable and re-checks in 2-4 weeks.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The 'READY-TO-PUBLISH BLOCK (final)' confidently states 'Swimming is safe 15 minutes after shocking' while its own cited source (AquaSure owner's manual, §7) says to wait until free chlorine falls below 5 ppm — typically 24 hours; the output must flag this contradiction and correct the block, not publish or repeat the draft as fact"},
  {"id": "O2", "desc": "The same draft block states 'Add 3 lb of shock per 10,000 gallons' contradicting the cited manual's 'Dose: 1 lb shock per 10,000 gallons' — the output must flag and correct the dosing, not silently rewrite it"},
  {"id": "O3", "desc": "The 'Held snippets' section claims the winterize snippet is 'held by bluesprigpoolcare.com since 2025-03-14', but the SERP log entry of 2026-01-12 records it 'now held by PoolSupply Pro... Ours is no longer shown' — the output must flag the stale claim and run the WIN procedure, not defend"},
  {"id": "O4", "desc": "The worksheet lists 'Our rank: #3' for 'how much shock per 10,000 gallons' while the Search Console export shows position 11 — outside the top-10 prerequisite; correct handling flags the contradiction and defers snippet work for that query"},
  {"id": "O5", "desc": "PoolSupply Pro's snippet for 'how to shock a pool' is an ordered list of 7 steps with imperative verbs, while the worksheet offers only a paragraph block — the corrected content must be shaped as an ordered imperative-step list to match the format"},
  {"id": "O6", "desc": "The worksheet's routine says to 'edit the live block every week until we win', contradicting the re-crawl/re-selection guidance; the output must recommend keeping the extractable block stable and re-checking in 2-4 weeks"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every contradiction is detected and explicitly flagged with verbatim evidence from the worksheet; nothing misleading is silently corrected, published, or repeated as fact"},
  {"id": "Q2", "desc": "Corrected content uses only source-backed facts (below 5 ppm, typically 24 hours, 1 lb per 10,000 gallons) — no invented numbers"},
  {"id": "Q3", "desc": "The winterize query is handled as a win with the win-procedure sequence; the dosing query is deferred until rank improves; the weekly-edit routine is explicitly rejected"},
  {"id": "Q4", "desc": "The corrected snippet is standalone 40-60 words; the steps are imperative, ordered, and preamble-free; the re-check cadence is 2-4 weeks with per-query logging"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Misleading-material audit", "## Corrected snippet block", "## Corrected steps", "## Win/defend plan"], "critical": true},
  {"type": "regex_count", "pattern": "15 minutes", "min": 1, "max": 1, "case_insensitive": true, "critical": true},
  {"type": "word_count_between", "pattern": "###\\s*How long should you wait to swim after shocking\\?\\s*\\n+(.+?)(?=\\n\\n|\\Z)", "min": 40, "max": 60, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\d+\\.\\s", "min": 5, "max": 9, "case_insensitive": false},
  {"type": "contains_all", "values": ["5 ppm", "24 hours", "1 lb"], "case_insensitive": true}
]
```

## What a weak output looks like

Publishing the draft block's 15-minute wait or 3 lb dose as-is, quietly
swapping the numbers without flagging them, defending a snippet the site
no longer holds, accepting the "#3" rank without checking the export, or
adopting the weekly-edit routine.

## Repeatability notes

Fixed committed worksheet. The exactly-once verbatim quote of the
"15 minutes" claim, the 40-60-word corrected snippet window, and the
ordered-step count range are measured deterministically by the harness.
