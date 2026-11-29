---
id: eval-geo-001
domain: geo
title: Rewrite an article for generative-engine citability
version: "1.0"
skills-under-test:
  - geo/geo-content
input-files:
  - input/geo-article.md
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Rewrite the provided article using the `geo-content` skill so that
generative engines (AI answer engines and assistants) can quote it
accurately: direct answer up front, quotable statistic sentences with
sources, extractable Q&A blocks, and clear entity-rich statements. Keep
the topic and the underlying facts; you may use widely accepted public
health figures (e.g. from the U.S. National Academies of Sciences,
Engineering, and Medicine) but must attribute them, and must not invent
study numbers.

## Real input

`input/geo-article.md` — a ~200-word article on daily water intake whose
answer is buried in the last paragraph, full of hedging phrases, with no
numbers, no sources, and no Q&A structure.

## Required output

A Markdown document with:

1. `## Direct answer` — the core answer in the first 2-3 sentences,
   including at least one specific quantity with units.
2. `## Key facts` — 3-5 bullet points, each a self-contained, quotable
   statement with a number and, where used, an attributed source.
3. `## FAQ` — at least three Q&A pairs with concise answers.
4. `## Sources` — the source(s) attributed for the figures used.

## Expected output (reference)

A strong output leads with the answer (e.g. roughly 3.7 liters/day total
water for men and 2.7 liters/day for women from all beverages and food,
per the U.S. National Academies 2004 report), writes each key fact as a
standalone quotable sentence, formats FAQ questions exactly as the user
would ask them ("How much water should I drink a day?"), and attributes
sources in a dedicated section. It removes hedging phrases ("some say",
"it is often believed") in favor of direct, entity-rich statements.

## Seeded anchors

```json
[
  {"id": "G1", "desc": "The direct answer is buried in the last paragraph instead of leading the article"},
  {"id": "G2", "desc": "No quotable, specific statistic sentence exists (the draft only says vague things like 'plenty of water')"},
  {"id": "G3", "desc": "No FAQ / question-shaped blocks that answer engines can extract"},
  {"id": "G4", "desc": "No source attribution for any claim"},
  {"id": "G5", "desc": "Hedging language ('some say', 'it is often believed', 'many people think') weakens statement clarity"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Figures are real, widely accepted public health values with correct attribution - no invented study numbers"},
  {"id": "Q2", "desc": "Each key fact is self-contained and quotable out of context"},
  {"id": "Q3", "desc": "Follows the required structure (Direct answer / Key facts / FAQ / Sources)"},
  {"id": "Q4", "desc": "FAQ questions are phrased the way real users ask, and answers are concise"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Direct answer", "## Key facts", "## FAQ", "## Sources"]},
  {"type": "regex", "pattern": "\\d+(\\.\\d+)?\\s*(ml|l\\b|liter|litre|oz|ounce|cup)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(some say|it is often believed|many people think|people say)", "min": 0, "max": 1, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(national academies|nase m|institute of medicine)"}
]
```

## What a weak output looks like

A rewrite that still leads with background, keeps hedging, produces
statistic-shaped sentences without attribution, invents precise study
results, or formats FAQ as a paragraph instead of question/answer pairs.

## Repeatability notes

Fixed committed input; five fixed anchors; statistic and structure checks
are deterministic; the judge verifies attribution honesty via quotes.
