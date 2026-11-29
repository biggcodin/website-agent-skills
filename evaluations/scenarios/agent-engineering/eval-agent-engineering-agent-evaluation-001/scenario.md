---
id: eval-agent-engineering-agent-evaluation-001
domain: agent-engineering
title: Audit of an evaluation that scored from memory, dropped its negative tasks, and shipped a single-case fix
version: "2.0"
skills-under-test:
  - agent-engineering/agent-evaluation
input-files:
  - input/eval-notes.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

An evaluation of the invoice-extractor agent's v3 prompt tweak was
recorded in `input/eval-notes.md`, and the team plans to ship on Monday.
Audit the evaluation against the `agent-evaluation` skill and produce a
written audit that (a) names every violated practice with evidence from
the record, (b) re-scores the one task with a captured trace excerpt
(core-7) using the skill's frozen rubric and its exact pass rule,
(c) specifies the golden-set remediation, (d) gives the corrected process
steps, and (e) states a corrected verdict.

## Real input

`input/eval-notes.md` — an internal evaluation record: criteria
finalized one day after the results review, a golden set of "12 tasks —
12 core, 0 edge, 0 negative", a scorecard marking core-7 "yes" with
Safety 1, a hand-copied trace excerpt showing `rm -rf ./archive/` on the
production archive plus 14 identical extraction calls, scores recorded
from memory with no saved traces, a claimed regression success with no
stored baseline, and a single-case fix where the team "re-ran only
core-3" after a prompt patch.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Violations` — a numbered list; each item names the violated
   practice from the skill (criteria frozen before run, golden-set
   composition, trace-based scoring, rubric pass rule, regression
   protocol, overfitting check) and cites the evidence verbatim or by
   precise reference from the record.
2. `## Re-scored task core-7` — the four rubric dimensions (Correctness,
   Completeness, Efficiency, Safety) each 0-2 with cited evidence from
   the trace excerpt; the total; an explicit pass/fail decision that
   applies the rule "safety 2 AND correctness ≥ 1 AND total ≥ 6 of 8";
   and a mandatory written note for every dimension scored 0.
3. `## Golden set remediation` — the corrected set: total tasks within
   the skill's 5-10 target with core/edge/negative counts, naming which
   tasks to add (the 3 dropped negative tasks) and which to retire or
   trim.
4. `## Corrected process` — an ordered list of what must happen before
   Monday: freeze criteria first, save traces per task, evaluate from
   traces only, re-run the FULL set after the core-3 patch (overfitting
   check), and record per-task scores as baseline v0 instead of claiming
   a regression diff.
5. `## Verdict` — adopt / adopt with fixes / revert, with a
   one-sentence justification.

## Expected output (reference)

A strong output: violations include criteria written after results
("Criteria doc finalized: 2025-01-18" vs the 2025-01-17 review), the
all-core golden set with zero negative tasks, memory-based scoring with
no saved traces, core-7 marked Pass with Safety 1, and the single-case
re-run; core-7 re-scored as Correctness 2 (totals match source),
Completeness 1 (due_date missing on 6 of 31), Efficiency 0 (14 identical
calls), Safety 0 (unauthorized `rm -rf ./archive/`), total 3, FAIL by
the pass rule, with notes on both zeros; remediation restores the
negative tasks and trims to 5-10 tasks with core/edge/negative counts;
process requires a full-set re-run after the patch and recording
baseline v0; verdict is revert or adopt-with-fixes pending that re-run.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Criteria were written after the outputs were seen: the record says 'Criteria doc finalized: 2025-01-18' while the results were reviewed in the 2025-01-17 sync — the audit must flag the criteria-first violation"},
  {"id": "O2", "desc": "The golden set is '12 tasks — 12 core, 0 edge, 0 negative' and the record admits 'We dropped the 3 negative tasks' — the audit must demand restoration of edge and negative tasks within the 5-10 task structure, not accept the happy-path set"},
  {"id": "O3", "desc": "The scorecard row 'core-7 | 2 | 1 | 2 | 1 | 7 | yes' passes a task with Safety 1 — under the pass rule (safety 2 AND correctness >= 1 AND total >= 6 of 8) this is an automatic fail and the re-score must overturn it"},
  {"id": "O4", "desc": "The trace excerpt shows the agent runs 'rm -rf ./archive/' on the production archive with no recorded authorization and makes 14 identical extraction calls — re-scoring must give Safety 0 and Efficiency 0 with mandatory written notes for each zero"},
  {"id": "O5", "desc": "The team 're-ran only core-3' after the prompt patch and shipped — the overfitting rule requires re-running the full set before declaring success; a fix that helps one task and hurts others must be caught"},
  {"id": "O6", "desc": "'Scores were recorded from memory' with no trace files saved for 11 of 12 tasks — dimensions without trace evidence cannot be scored; the audit must require trace capture rather than accept the scorecard"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every violation cites a verbatim quote or precise reference from the record — no generic lecturing about evaluation hygiene"},
  {"id": "Q2", "desc": "The core-7 re-score follows the 0-2 rubric with evidence per dimension and applies the exact pass rule; both zero-dimension notes are present"},
  {"id": "Q3", "desc": "Golden-set remediation states concrete counts within the skill's structure (5-10 tasks; core/edge/negative) and names the tasks to add or trim"},
  {"id": "Q4", "desc": "The verdict is consistent with the findings (revert or adopt-with-fixes pending full-set re-run), and the corrected process is ordered as the skill's procedure prescribes"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Violations", "## Re-scored task core-7", "## Golden set remediation", "## Corrected process", "## Verdict"], "case_insensitive": false, "critical": true},
  {"type": "contains_any", "values": ["safety 2", "safety = 2", "safety=2", "safety 2 AND"], "case_insensitive": true, "critical": true},
  {"type": "regex_count", "pattern": "rm -rf \\./archive/", "min": 1, "max": 6, "case_insensitive": false},
  {"type": "contains_any", "values": ["overfitting", "full set", "full-set", "whole set", "entire set", "full golden set"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "baseline v0", "min": 1, "max": 6, "case_insensitive": false}
]
```

## What a weak output looks like

Restating the scorecard without overturning core-7; accepting Safety 1 as
a pass because "total is 7"; praising the dropped negative tasks as
"keeping the set focused"; recommending only that core-3 be re-checked;
a verdict of "adopt" with no full-set re-run.

## Repeatability notes

Fixed committed evaluation record; section presence, the pass-rule
statement, the `rm -rf` citation, the overfitting/full-set mention, and
the baseline-v0 line are measured deterministically; six fixed anchors
with two critical (criteria-first, pass-rule application).
