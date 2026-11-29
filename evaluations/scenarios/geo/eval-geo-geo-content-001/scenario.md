---
id: eval-geo-geo-content-001
domain: geo
title: Rewrite an unsourced slotting guide into claim-evidence passages with provenance
version: "2.0"
skills-under-test:
  - geo/geo-content
input-files:
  - input/slotting-draft.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

## Task

Vantera Logistics' guide "Warehouse Slotting: The Complete Guide" is not being cited by AI answer engines for questions like "what is warehouse slotting" and "does slotting reduce picker travel time", while thinner competitor pages are. Using the geo-content method, rework the draft into citable material: define the entity up front, convert the body into self-contained claim-evidence passages of 40-60 words, attach honest provenance to every number, handle the unattributed quote honestly, and expose freshness signals. Use only facts and figures already present in the draft — do not invent data, sources, people, or quotes.

## Real input

`input/slotting-draft.md` — a ~45-line draft guide (~430 words) that opens with company puffery instead of an entity definition, contains two orphan-reference sentences ("This is important because...", "As mentioned above..."), states "Slotting can cut picker travel time by up to 30%." and "Most warehouses see a full ROI within months" with no source, date, or sample size, includes a quote from an unnamed "leading supply-chain consultant", uses the acronyms WMS, SKU, 3PL, and ABC analysis without explanation, buries the method-level travel-time figures in a table with no caption row, and shows no publish or updated dates. The draft does contain one real, usable data basis: Vantera's 2024 benchmark cohort of 214 re-slot projects across 41 facilities.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Entity definition` — one 40-60-word paragraph defining warehouse slotting in the shape "<Entity> is a <category> that <defining differentiator>", followed by 2-4 key facts (who, scale, since when) drawn from the draft.
- `## Target claims` — 3-6 one-line claims this page should be cited for.
- `## Citable passages` — exactly 3 passages, each labeled `Passage 1|2|3 — claim: <the claim>` and each 40-60 words, fully self-contained (readable out of context, no "as mentioned above" openers, no orphan pronouns, no unexplained acronyms). At least one passage must contain a statistic with provenance in the form `(n=<count>, <source>, <Month YYYY>)`.
- `## Provenance fixes` — one line per number in the draft: the original unsupported claim, then the rewritten sentence with provenance built only from the draft's own data (the 2024 cohort), or an explicit note that no defensible number exists and the claim must be reframed or dropped.
- `## Quote handling` — one short paragraph stating what happens to the unnamed consultant quote and why fabricated attribution is not an option.
- `## Freshness` — the lines `Published: <Month DD, YYYY>` and `Updated: <Month DD, YYYY>` (any plausible dates consistent with the 2024 cohort), plus one in-content data-vintage sentence.

## Expected output (reference)

A strong output opens with a 40-60-word entity definition ("Warehouse slotting is the practice of assigning every SKU a storage location based on ... so that ..."), lists 4-6 target claims, and writes three passages that quote well out of context — for example a passage pairing a defensible travel-time range with "(n=214 re-slot projects across 41 facilities, Vantera customer telemetry, January-December 2024)", replacing the "up to 30%" marketing claim with what the cohort actually supports. It reframes or drops "full ROI within months" rather than decorating it with a fake citation, removes the unnamed quote (explicitly refusing to invent an attribution), spells out first-use acronyms (SKU, WMS, 3PL, ABC analysis), and shows publish/updated dates plus a data-vintage sentence inside the content.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "No entity definition block: the draft opens with company puffery ('At Vantera Logistics, we've spent fifteen years helping distribution centers...') instead of a 40-60-word '<Entity> is a <category> that <differentiator>' definition within the first ~200 words"},
  {"id": "O2", "desc": "Orphan-reference sentences that cannot be quoted out of context: 'This is important because it directly affects your cost per pick' and 'As mentioned above, ABC analysis should drive your layout decisions'"},
  {"id": "O3", "desc": "Statistics with no provenance: 'Slotting can cut picker travel time by up to 30%.' and 'Most warehouses see a full ROI within months' carry no source, date, unit, or sample size, and the table figures (18-24%, 9-14%, 12-20%, 15-22%) have no caption takeaway or stated basis"},
  {"id": "O4", "desc": "Unattributed quote: 'A leading supply-chain consultant once called slotting \"the highest-leverage, lowest-cost move in warehousing\"' names no person or role, inviting fabricated attribution"},
  {"id": "O5", "desc": "Unexplained acronyms in would-be answer passages: WMS, SKU, 3PL, and ABC analysis are used without definition, breaking the self-contained-passage rule"},
  {"id": "O6", "desc": "No freshness or extraction signals: the page shows no publish/updated dates anywhere, and the only method-level figures live in a table with no caption row summarizing the takeaway"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every number in the rewrite traces to the draft's own data (the 2024 benchmark cohort of 214 re-slot projects across 41 facilities); nothing invented — no fabricated source, person, study, or quote attribution"},
  {"id": "Q2", "desc": "Each citable passage is genuinely self-contained: reads correctly in isolation, states the claim first, then evidence, with any scope limitation at the end"},
  {"id": "Q3", "desc": "Entity definition is 40-60 words in the is-a-category-that shape and sits first; sections follow the required order"},
  {"id": "Q4", "desc": "Provenance fixes are honest: unsupported claims are reframed or dropped rather than decorated with invented citations; the quote is removed or paraphrased, never attributed to an invented person"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Entity definition", "## Target claims", "## Citable passages", "## Provenance fixes", "## Quote handling", "## Freshness"]},
  {"type": "regex_count", "pattern": "^(as mentioned above|this is important because|as we discussed|as noted above)", "min": 0, "max": 0, "case_insensitive": true, "critical": true},
  {"type": "word_count_between", "pattern": "## Citable passages(.+?)(?=\\n## )", "min": 100, "max": 280, "case_insensitive": false},
  {"type": "regex", "pattern": "\\(n\\s*=\\s*\\d+", "case_insensitive": false},
  {"type": "regex", "pattern": "(Published|Updated):\\s*(January|February|March|April|May|June|July|August|September|October|November|December)\\s+\\d{1,2},\\s*20\\d{2}", "case_insensitive": false}
]
```

## What a weak output looks like

Passages that still open with "This is important because" or lean on pronouns, a 30% claim kept but given an invented source or study, the consultant quote attributed to a made-up name, an entity definition that is really company puffery, or freshness lines that contradict the draft's 2024 data.

## Repeatability notes

Fixed committed draft; forbidden-opener and provenance checks are deterministic; the judge verifies honest provenance (no invented sources, people, or numbers) via verbatim quotes.
