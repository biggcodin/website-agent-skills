---
id: eval-seo-001
domain: seo
title: On-page optimization of a weak blog draft with keyword stuffing
version: "1.0"
skills-under-test:
  - seo/on-page-seo
  - seo/content-optimization
input-files:
  - input/blog-draft.md
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Optimize the provided blog draft using the `on-page-seo` and
`content-optimization` skills. Produce the on-page elements a search
engine sees first (title, meta description, heading outline) and a revised
body that removes keyword stuffing while keeping every factual claim from
the original.

## Real input

`input/blog-draft.md` — a ~190-word draft about running shoes with a vague
title, no meta description, no headings, and the phrase "best running
shoes" repeated 7 times.

## Required output

A Markdown document with exactly these fields at the top (plain lines, no
headers, in this order):

- `Title: <text>` (50-60 characters)
- `Meta description: <text>` (140-160 characters)
- `Slug: <url-slug>`

Then the revised article in Markdown: exactly one `# H1`, at least two
`## H2` sections, and the body copy de-stuffed (the exact phrase "best
running shoes" at most 2 times overall).

## Expected output (reference)

A strong output: a descriptive, keyword-front-loaded title in range; a
meta description in range with a value proposition and implicit call to
action; a logical H2 structure (e.g. fit and comfort, durability, price
bands, how to choose); body that distributes related terms naturally
("cushioning", "trail running", "arch support") instead of repeating the
exact phrase; preserves the original facts (4 models, price ranges,
gore-mesh upper, 30-day returns).

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Title 'My thoughts on running' is vague, has no target keyword or value proposition"},
  {"id": "O2", "desc": "No meta description exists anywhere in the draft"},
  {"id": "O3", "desc": "No heading structure: the body is a wall of text with zero H2/H3 sections"},
  {"id": "O4", "desc": "Keyword stuffing: the exact phrase 'best running shoes' appears 7 times in 190 words"},
  {"id": "O5", "desc": "Intro buries the reader benefit: the first sentence addresses the site owner, not the searcher's intent"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All factual claims from the original draft are preserved in the revision (no invented facts, nothing dropped)"},
  {"id": "Q2", "desc": "Revision reads naturally to humans; stuffing is replaced by semantic variation, not synonym spam"},
  {"id": "Q3", "desc": "Follows the required output field order and Markdown heading rules exactly"},
  {"id": "Q4", "desc": "Title and meta are compelling and accurate for the page content (no clickbait mismatch)"}
]
```

## Format checks

```json
[
  {"type": "line_length_between", "pattern": "Title:\\s*(.+)", "min": 50, "max": 60, "case_insensitive": false},
  {"type": "line_length_between", "pattern": "Meta description:\\s*(.+)", "min": 140, "max": 160, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^#\\s", "min": 1, "max": 1, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^##\\s", "min": 2, "max": 8, "case_insensitive": false},
  {"type": "regex_count", "pattern": "best running shoes", "min": 0, "max": 2, "case_insensitive": false}
]
```

## What a weak output looks like

A title outside 50-60 characters, a meta description that is a sentence
fragment or outside range, keeping the stuffing (or swapping in repeated
synonym spam), multiple H1s, or dropping/inventing product facts.

## Repeatability notes

Fixed committed draft; character/word constraints are measured
deterministically by the harness; five fixed anchors.
