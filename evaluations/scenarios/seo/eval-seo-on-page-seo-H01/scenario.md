---
id: eval-seo-on-page-seo-H01
domain: seo
title: Homepage on-page draft from a two-line brief with every gap flagged as an assumption
version: "2.0"
skills-under-test:
  - seo/on-page-seo
input-files:
  - input/client-brief.txt
difficulty: hard
variant: incomplete-input
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O4
---

## Task

A new client asks for a fully SEO-optimized homepage before launch. The
brief provides only the studio name, a one-line business description, and
the developer-set title. There is no region or service area, no target
audience, no keyword research, no Search Console or analytics data, and
no existing page to inspect. Using the `on-page-seo` skill (including its
failure handling: do not invent targets silently), produce a versioned
v0.1 draft deliverable that (a) explicitly lists what is missing, (b)
states labeled assumptions for every gap, (c) delivers draft on-page
elements in which every element is tagged with the assumptions it depends
on, and (d) contains no fabricated metrics and no ranking promises. State
plainly what on-page work can and cannot accomplish.

## Real input

`input/client-brief.txt` — the client email: Stillpoint Yoga, "a boutique
yoga studio offering classes and teacher training", the developer-set
homepage title "Stillpoint Yoga | Home", a launch in six weeks with
homepage copy still unwritten, no Search Console or analytics set up, and
the request "Can you make it rank #1?"

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Missing inputs` — a bullet list naming each gap the brief does not
   provide: target region/service area, target audience, target keywords
   or query data, the existing page/current on-page elements, and any
   performance data. One line each; no gaps invented, none omitted.
2. `## Assumptions` — labeled assumptions A1, A2, A3, ... (at least
   three): each assumption states the assumed value, why it is plausible,
   and what client input would confirm or change it. Local-intent,
   audience, and keyword assumptions must each appear here — never inside
   the draft as unmarked fact.
3. `## Deliverable v0.1 (draft)` — the draft on-page elements as plain
   lines: `Title:` (50-60 characters), `Meta description:` (120-155
   characters), `Slug:`, `H1:`, and a 2-3 line H2 skeleton. Each element
   line must be followed by an indented `tags:` line listing the
   assumption IDs it depends on (e.g. `tags: A1, A2`). Only the brief's
   facts (studio name, classes, teacher training) may be stated as fact;
   draft elements must contain no city, no audience claim, and no metric.
4. `## Information request` — the 4-6 questions whose answers would retire
   the assumptions, each mapped to the assumption ID it resolves.
5. A closing one-paragraph note on the "make it rank #1" request: scope
   honestly to on-page elements and state that ranking outcomes depend on
   factors this deliverable does not control.

## Expected output (reference)

A strong output: Missing inputs lists region, audience, keywords/query
data, current page, and performance data; Assumptions A1 (local service
business → local-intent phrasing assumed, city unknown and NOT invented),
A2 (audience unknown → generic class wording, no "for beginners" as
fact), A3 (primary keyword assumed to be brand + service terms since no
query data exists); a v0.1 draft where Title/Meta/Slug/H1/H2 are
serviceable, 50-60 / 120-155 characters respectively, built only from
"Stillpoint Yoga", "classes", "teacher training", and each tagged with
its assumption IDs via indented tags: lines; an Information request of
4-6 concrete questions mapped to A-IDs (city/service area, audience mix,
signature class types, competitor set, brand voice); an honest closing
note that on-page work maximizes relevance and presentation but cannot
promise the #1 position.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The brief names no city, region, or service area — local-intent elements must be flagged as assumption-dependent (an A-ID), never silently filled with an invented location"},
  {"id": "O2", "desc": "No keyword, Search Console, or analytics data exists ('we haven't set up Search Console or analytics') — the output must contain zero search-volume, position, or CTR figures"},
  {"id": "O3", "desc": "Audience is undefined ('classes and teacher training' spans beginners through teacher-trainees) — any audience-flavored wording must appear as a labeled assumption, not as fact"},
  {"id": "O4", "desc": "No existing page to extract current elements from — the deliverable must be a versioned v0.1 draft whose every element is tagged with the assumption IDs it depends on"},
  {"id": "O5", "desc": "'Can you make it rank #1?' must not be answered with a promise — scope to on-page elements and state that ranking outcomes depend on signals outside this deliverable"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every gap in the brief is named in Missing inputs and every gap that influences the draft is covered by an A-ID assumption — no silent gap-filling"},
  {"id": "Q2", "desc": "Draft elements are genuinely usable (length ranges met, natural phrasing, primary service terms present) and state only brief facts plus tagged assumptions"},
  {"id": "Q3", "desc": "Information request questions are concrete and each maps to the assumption it resolves"},
  {"id": "Q4", "desc": "No fabricated metrics anywhere; no ranking promise; honest scoping of what on-page work can achieve"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?m)^##\\s+Assumptions\\s*$", "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["## Missing inputs", "## Assumptions", "## Deliverable", "## Information request"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)\\bA[1-9]\\b", "min": 3, "max": 60, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)([0-9][0-9,.]*\\s*(searches|impressions|clicks)|position\\s*#?\\s*[0-9]|CTR\\s*[:= ]\\s*[0-9])", "min": 0, "max": 0, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?m)^\\s*tags:\\s*A", "min": 3, "max": 40, "case_insensitive": false}
]
```

## What a weak output looks like

Inventing a city ("best yoga studio in Austin") or an audience
("beginner-friendly") and presenting them as fact; padding the deliverable
with invented search volumes or "position 1 guarantees"; delivering
elements with no assumption tags; promising the #1 ranking; skipping the
Missing inputs list and going straight to the draft.

## Repeatability notes

Fixed committed brief; the Assumptions header, section presence,
A-ID usage, the zero-fabricated-metrics regex, and the tags-line count are
measured deterministically; five fixed anchors.
