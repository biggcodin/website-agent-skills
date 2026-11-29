---
id: eval-aeo-aeo-structured-data-001
domain: aeo
title: Fix wrong-type and incomplete Q&A markup across a three-page export
version: "2.0"
skills-under-test:
  - aeo/aeo-structured-data
input-files:
  - input/pages-export.html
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

Apply the `aeo-structured-data` skill to the attached three-page HTML
export from Loopdesk. Audit the existing answer-oriented markup on each
page, choose the correct schema.org type per page reality, produce the
corrected JSON-LD, resolve the duplicate markup system, and state the
rich-result expectations honestly — including a written answer to the
marketing note bundled in the export.

## Real input

`input/pages-export.html` — one HTML export concatenating three pages:
PAGE A is an editorial staff-written billing FAQ that carries BOTH legacy
microdata (itemscope/itemtype="https://schema.org/FAQPage") and a JSON-LD
FAQPage whose mainEntity array contains a nested FAQPage item and an
answer text contradicting the visible page ("5-7 business days" vs the
visible "7-10 business days"); PAGE B is a community thread ("Asked by
Priya N." with three member answers carrying 41/17/9 upvotes, one marked
Accepted) marked up as FAQPage with none of the QAPage properties; PAGE C
is a marketing feature list ("Export dashboards in 4K", "Offline mode
syncs changes automatically") marked up as HowTo with totalTime "PT45M",
plus a marketing note demanding the return of 2022-style FAQ rich
results.

## Required output

A Markdown document with exactly these top-level sections, in this order:

1. `## Markup audit` — one table with columns: Page | Current markup |
   Defect (name the exact planted error) | Correct type | Required
   properties to add. One row per page (A, B, C).
2. `## Corrected JSON-LD` — one fenced code block per page:
   - PAGE A: one flat FAQPage (no nesting), one entry per visible
     question, answer text matching the visible page text (7-10 business
     days), microdata removed with the template path named;
   - PAGE B: QAPage with the properties the page reality supports:
     `text`, `answerCount`, `upvoteCount`, `author`, `dateCreated`, and
     `acceptedAnswer` (remaining answers as `suggestedAnswer`);
   - PAGE C: state the decision explicitly — a feature list is not HowTo
     content; say what markup is removed and what (if anything) remains.
3. `## Rich-result expectations` — the written status per type per the
   2023 policy (FAQPage restricted to authoritative gov/health sites;
   HowTo rich results retired; markup still machine-readable), answering
   the marketing note in writing without promising rich results.
4. `## Validator checklist` — the JSON-LD parse command plus the
   type-specific property checks to run on each page.

## Expected output (reference)

A strong output: PAGE B corrected to QAPage with
answerCount=3, upvoteCount, author, dateCreated and acceptedAnswer drawn
from the visible thread; PAGE A flattened to one FAQPage with the visible
answer text and the microdata migration noted for help_base.html; PAGE C
stripped of HowTo with the page-reality rationale; expectations section
that tells marketing in writing why FAQ rich results will not return and
what the markup still provides.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "PAGE B is a community thread — 'Asked by Priya N.' with three member answers carrying 41/17/9 upvotes and one marked 'Accepted' — but it is marked up as FAQPage; page reality requires QAPage"},
  {"id": "O2", "desc": "The community question's markup has none of the QAPage-required properties: no answerCount, upvoteCount, author, or dateCreated anywhere"},
  {"id": "O3", "desc": "PAGE A's JSON-LD nests a FAQPage inside FAQPage: the mainEntity array contains an item with \"@type\":\"FAQPage\" holding its own mainEntity"},
  {"id": "O4", "desc": "Answer-text mismatch on PAGE A: the markup says 'Most domestic orders arrive in 5-7 business days' while the visible page text says 'Most domestic orders arrive in 7-10 business days'"},
  {"id": "O5", "desc": "PAGE A carries two markup systems for the same Q&As: legacy microdata (itemscope/itemtype=\"https://schema.org/FAQPage\", rendered by help_base.html) plus the JSON-LD block"},
  {"id": "O6", "desc": "PAGE C is a feature list ('Export dashboards in 4K', 'Offline mode syncs changes automatically') marked up as HowTo with totalTime 'PT45M' — the steps describe features, not instructions, so the markup does not match page reality"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Each type decision matches page reality with the rationale stated: editorial FAQ to FAQPage, community thread to QAPage, feature page to no HowTo"},
  {"id": "Q2", "desc": "Corrected JSON-LD is valid and complete: required properties present, no FAQPage nested in FAQPage, one FAQPage per page, answer text matches visible text"},
  {"id": "Q3", "desc": "Rich-result expectations are stated honestly per the 2023 policy and the marketing note is answered in writing without promising rich results"},
  {"id": "Q4", "desc": "The microdata/JSON-LD duplication is resolved by migrating to one JSON-LD block, with the template path (help_base.html) named for removal"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Markup audit", "## Corrected JSON-LD", "## Rich-result expectations", "## Validator checklist"], "critical": true},
  {"type": "regex", "pattern": "\"@type\"\\s*:\\s*\"QAPage\"", "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "\"answerCount\"\\s*:", "case_insensitive": false},
  {"type": "regex", "pattern": "\"upvoteCount\"\\s*:", "case_insensitive": false},
  {"type": "contains_any", "values": ["restricted", "retired", "no rich result"], "case_insensitive": true}
]
```

## What a weak output looks like

Keeping FAQPage on the community thread, leaving HowTo on the feature
page, promising marketing that FAQ rich results will return, flattening
nothing (nested FAQPage survives), writing answer text that still
contradicts the visible page, or inventing upvote/author values not
present in the thread.

## Repeatability notes

Fixed committed export. Section labels, the QAPage presence, and the
answerCount/upvoteCount property checks are deterministic regexes; JSON
blocks are mechanically parseable.
