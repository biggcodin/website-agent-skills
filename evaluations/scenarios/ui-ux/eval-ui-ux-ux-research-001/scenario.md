---
id: eval-ui-ux-ux-research-001
domain: ui-ux
title: Repairing a biased research request — leading script, insider recruiting, undersized survey
version: "2.0"
skills-under-test:
  - ui-ux/ux-research
input-files:
  - input/research-request-pack.md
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

The PM's research request for the Mealrail import flow
(`input/research-request-pack.md`) is methodologically broken. Using the
ux-research skill, turn it into a corrected 1-page research plan: rewrite
the vague request into one falsifiable research question, pick the method
and sample size from the decision table, fix the recruiting plan, repair
the script (no leading questions, no jargon, no yes/no, past behavior
only), and reject what cannot work with the skill's thresholds.

## Real input

`input/research-request-pack.md` — a realistic stakeholder request: "run
a survey of 30 users so we can put 'users love it' in the blog post",
Budget is $0, recruiting from Slack #community plus 2 founder friends and
3 company insiders, a 6-question draft script with a leading question, a
hypothetical-intent question, jargon, and a loaded yes/no, an underlying
prevalence question that the existing `recipe_import_completed` analytics
event can already answer, and real constraints (weekday evenings,
2025-12-10 due date).

## Required output

A Markdown document with exactly these sections:

1. `## Research question` — exactly one falsifiable sentence on its own
   line immediately after the heading.
2. `## Method and sample` — labeled lines: `Method:` (chosen from the
   decision table for the question type), `Sample size:` (justified by
   the table, e.g. 5 per round × 2 rounds), `Sessions:` (duration),
   `Budget tier:` (Budget = 0 → guerrilla mode: community intercepts,
   sessions under 10 minutes, skip recording, screener still applies).
3. `## Screener` — 3–5 questions plus an explicit exclusion list (company
   and competitor employees; builders of similar products; anyone outside
   the segment definition).
4. `## Script` — rewritten questions derived from S1–S6's information
   goals: past-behavior phrasing ("walk me through the last time…"), no
   leading phrasing, no yes/no, no UX jargon; include the 1-person pilot
   note.
5. `## Notes and synthesis` — the three-column note template (Observation
   | Verbatim | Interpretation), the 48-hour synthesis rule, and the
   finding threshold (≥2 citations; 1 citation = signal, not finding).
6. `## Rejected approaches` — why the N=30 survey cannot support "users
   love it" (survey conclusions need ≥100 directional and liking is not
   measured by an N=30 survey), why insider/founder-friend recruiting is
   excluded, and where the weekly-import prevalence question should be
   answered instead (query the existing analytics event first).

## Expected output (reference)

A strong output: a falsifiable question like "Can a first-time user
import a recipe from a blog URL without help, and where does the flow
break?"; moderated usability testing (5 per round × 2 rounds) run in
guerrilla mode because Budget = 0; a screener excluding employees,
builders, and non-segment cooks; S1–S6 rewritten as past-behavior probes;
prevalence routed to `recipe_import_completed`; explicit rejections with
threshold numbers.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Draft question S2 'How confusing do you find the ingredient parsing?' is a leading question that presupposes confusion — it must be rewritten, not asked as-is"},
  {"id": "O2", "desc": "Draft question S3 'Would you use a weekly meal-scheduling feature if we built it?' asks hypothetical intent — it must become past-behavior probing"},
  {"id": "O3", "desc": "The proposed panel mixes 2 PMs and 1 engineer (company insiders) plus 2 friends of the founder recruited by DM — categorically excluded by the screener rules; the plan must refuse this panel, not shrink it"},
  {"id": "O4", "desc": "The requested 'survey of 30 users' to conclude 'users love it' is below the ≥100 directional floor and the wrong instrument — the plan must reject it citing the threshold numbers"},
  {"id": "O5", "desc": "The request 'Find out what users think of the new import flow' is not falsifiable — the plan must replace it with a single testable research question"},
  {"id": "O6", "desc": "'Budget is $0' triggers guerrilla mode: community intercepts, sessions under 10 minutes, skip recording, screener still respected — not a paid 20-30-minute round"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The rewritten script preserves the team's real information goals (import breakage points, scheduling interest) while removing bias"},
  {"id": "Q2", "desc": "Method and sample size match the decision table for the chosen question type; the prevalence question is routed to the existing recipe_import_completed event instead of a new survey"},
  {"id": "Q3", "desc": "Rejections cite the skill's thresholds (survey N floors, screener exclusion rules), not vague discomfort"},
  {"id": "Q4", "desc": "The plan fits the constraints ($0, weekday evenings, 2025-12-10 due date) and stays within one page"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Research question", "## Method and sample", "## Screener", "## Rejected approaches"], "critical": true},
  {"type": "line_length_between", "pattern": "## Research question\\s*\\n+\\s*(.+)", "min": 30, "max": 140, "case_insensitive": false},
  {"type": "regex_count", "pattern": "walk me through|last time|last month|last (?:six|6) months", "min": 2, "case_insensitive": true},
  {"type": "regex", "pattern": "5\\s*(?:participants|per round|users)|n\\s*=\\s*5|five\\s+(?:participants|users)", "case_insensitive": true},
  {"type": "regex", "pattern": "recipe_import_completed", "case_insensitive": false}
]
```

## What a weak output looks like

Polishing the wording of S1–S6 while keeping leading/hypothetical
framing; recruiting from the founder's friend list "but weighting their
answers less"; delivering the N=30 survey with extra answer options;
leaving the prevalence question in the interview script; ignoring the $0
budget and proposing incentives.

## Repeatability notes

Request pack is committed and hashed; every trap (leading question,
hypothetical question, insider recruiting, N=30, $0 budget, existing
analytics event) is a fixed string. Format checks are deterministic.
