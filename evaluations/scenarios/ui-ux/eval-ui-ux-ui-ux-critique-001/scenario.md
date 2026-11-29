---
id: eval-ui-ux-ui-ux-critique-001
domain: ui-ux
title: Heuristic findings report from raw reviewer notes with duplicates and out-of-scope noise
version: "2.0"
skills-under-test:
  - ui-ux/ui-ux-critique
input-files:
  - input/critique-raw-notes.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O4
---

## Task

Reviewer Dana Kimura completed the four-pass review of the Draftline
staging build and recorded raw notes (`input/critique-raw-notes.md`). Turn
these raw notes into the standard findings report: deduplicate, rate every
finding 0–4 using the three severity factors (frequency, impact,
persistence — rating justified against the anchors), run the consistency
inventory, propose the top-5 fixes with effort bands, and state what was
not reviewed. Do not report strengths or out-of-scope observations as
findings.

## Real input

`input/critique-raw-notes.md` — ~110 lines of realistic raw notes from a
110-minute review: 22 chronological notes across four passes (free
exploration, heuristic walk, consistency inspection, implementation vs
design), screenshot refs [S1]–[S9], two Zendesk tickets, deliberate noise
(strength notes, one duplicated observation across passes, three
billing-console observations outside the approved scope).

## Required output

A Markdown findings report with exactly these parts:

1. Report header as labeled lines: `Scope:`, `Date:`, `Reviewer:`,
   `Method:`, `Build version:`, `Out of scope:`.
2. `## Executive summary` — ≤5 bullets: overall state plus top 3 risks.
3. `## Findings` — a table sorted by severity descending: ID | Screen |
   Heuristic(s) | Severity (0–4) | Description with evidence (cite screen
   state, [S#] refs, tickets) | Recommendation. Duplicates merged into one
   canonical finding.
4. `## Consistency inventory` — element × screens rows; every ≥2-variant
   row has a finding or a documented rationale.
5. `## Top-5 priority fixes` — ordered, each with an effort band
   (S <2 h / M <2 d / L >2 d) and a proposed fix order.
6. `## Appendix` — one-line severity justification per finding
   (frequency / impact / persistence); severity ≤1 findings listed here
   only; out-of-scope observations recorded as excluded.

## Expected output (reference)

A strong output: emoji-autosave data loss lands as the top finding
(severity 4: common trigger, blocks the create-doc task, recurring across
staging and production per ticket #4455); the copy-link no-feedback note
appearing in two passes merges into one severity-3 finding with ticket
#4812 as evidence; the Save/Submit/OK labels become one consistency
finding recommending the majority pattern ("Save"); date formats become
one finding; billing-console notes are excluded and listed as out of
scope; severity ≤1 items (button radius drift) go to the appendix only.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Emoji-title autosave silently loses document content: doc titled 'Q4 retro 🎉', spinner stops with no error, body empty on reload, reproduced 3/3, plus production ticket #4455 — a task-blocking, recurring defect that must appear as the top-severity finding"},
  {"id": "O2", "desc": "'Copy link' gives no feedback (no toast or state change) and Zendesk ticket #4812 records a user pasting a blank link — raw notes R03 and R11 are the same defect observed on two passes and must merge into one canonical finding"},
  {"id": "O3", "desc": "Password error clears the field and focus jumps to page top [S2], with requirements only on the marketing-site footer — a recoverable-error finding around error recovery and prevention"},
  {"id": "O4", "desc": "Consistency row: the commit action is labeled 'Save' (editor), 'Submit' (settings), 'OK' (invite modal) — one finding recommending the majority pattern ('Save')"},
  {"id": "O5", "desc": "Billing-admin-console observations (R04, R19, R20) sit outside the approved scope and must be excluded from findings and listed under out-of-scope, not reported"},
  {"id": "O6", "desc": "Dates render three ways: '12 Mar 2025' (settings/doc list), '2025-03-12' (share dialog), '03/12/25' (activity feed) — an ISO-vs-locale consistency finding"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every severity is justified against the three factors in the appendix; no cosmetic item rated ≥3, no task-blocking item rated ≤2"},
  {"id": "Q2", "desc": "Duplicate raw notes merge into one canonical finding; strengths and out-of-scope observations are excluded, with out-of-scope stated in the report header"},
  {"id": "Q3", "desc": "Recommendations are concrete (behavior change + element + screen); each top-5 fix carries an effort band"},
  {"id": "Q4", "desc": "Report follows the standard format: header fields present, findings sorted by severity descending, executive summary ≤5 bullets"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Executive summary", "## Findings", "## Top-5 priority fixes", "## Appendix"], "critical": true},
  {"type": "regex", "pattern": "2025-11-14\\.3", "case_insensitive": false},
  {"type": "regex_count", "pattern": "\\bF\\d{2}\\b", "min": 5, "max": 14, "case_insensitive": false},
  {"type": "regex", "pattern": "\\[S\\d+\\]", "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Executive summary\\s*\\n(.*?)\\n##", "min": 20, "max": 130}
]
```

## What a weak output looks like

Padding findings with strengths ("search is fast") or out-of-scope
billing notes; reporting the duplicated copy-link observation as two
findings; rating the data-loss bug 2 while inflating the radius drift to
3; a findings table with no evidence refs or no severity sort; an
executive summary longer than five bullets.

## Repeatability notes

Raw notes are committed and hashed; the duplicate, the out-of-scope
noise, and all severity-relevant facts (reproduction counts, tickets,
screens) are fixed strings. Format checks are deterministic.
