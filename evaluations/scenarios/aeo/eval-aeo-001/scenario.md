---
id: eval-aeo-001
domain: aeo
title: Reformat an answer for featured-snippet eligibility
version: "1.0"
skills-under-test:
  - aeo/featured-snippets
  - aeo/aeo-content
input-files:
  - input/snippet-question.md
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Reformat the provided Q&A content using the `featured-snippets` skill so
the answer is eligible for a search-engine featured snippet: a
definition-style direct answer paragraph of 40-60 words immediately
after the question, followed by a compact ordered list of steps, then
optional supporting details. Keep the technical content correct.

## Real input

`input/snippet-question.md` — a real user question ("How do I compress
images for the web?") with a rambling 130-word draft answer that buries
the key steps and never states a direct definition-style answer.

## Required output

A Markdown document with exactly:

1. `## Direct answer` — one paragraph of 40-60 words that answers the
   question completely on its own, starting with a definition-style
   sentence (e.g. "Image compression is the process of ...").
2. `## Steps` — an ordered list (1., 2., ...) of 5-7 concrete steps,
   each starting with a verb.
3. `## Details` — at most 3 short supporting bullets (tools, formats,
   common pitfalls).

## Expected output (reference)

A strong output: a 40-60 word paragraph that defines image compression
and summarizes the workflow (choose modern format, resize to display
dimensions, compress with target quality, verify quality), a numbered
step list with verb-first items (e.g. "Resize images to the largest
displayed size", "Convert to WebP/AVIF", "Export at quality 75-85",
"Check visible artifacts", "Automate the pipeline"), and short details.
No rambling, no repeated question restating.

## Seeded anchors

```json
[
  {"id": "A1", "desc": "No 40-60 word direct answer paragraph exists; the draft never defines or summarizes the process upfront"},
  {"id": "A2", "desc": "No ordered list of steps - the how-to is buried in prose, which fails snippet list eligibility"},
  {"id": "A3", "desc": "The draft rambles with background before any actionable content (buried lede)"},
  {"id": "A4", "desc": "Key actionable specifics (resize to display size, modern formats like WebP, quality ~75-85) are missing or vague in the draft"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Technical content is correct and specific (formats, quality ranges, tooling names) with no invented claims"},
  {"id": "Q2", "desc": "The direct answer stands alone - a reader sees only that paragraph and still gets the full answer"},
  {"id": "Q3", "desc": "Follows the required structure (Direct answer / Steps / Details) exactly"},
  {"id": "Q4", "desc": "Steps are verb-first, ordered logically, and each is a single action"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Direct answer", "## Steps", "## Details"]},
  {"type": "word_count_between", "pattern": "##\\s*Direct answer\\s*\\n+(.*?)(\\n\\n|\\Z)", "min": 40, "max": 60, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^\\d+\\.\\s", "min": 5, "max": 7, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)^\\s*\\d+\\.\\s+[A-Z]"}
]
```

## What a weak output looks like

A direct answer under 40 or over 60 words, a bulleted (unordered) list
where an ordered list is required, steps that are vague ("optimize your
images"), or background paragraphs before the direct answer.

## Repeatability notes

Fixed committed input; word-count eligibility is measured
deterministically by the harness; four fixed anchors.
