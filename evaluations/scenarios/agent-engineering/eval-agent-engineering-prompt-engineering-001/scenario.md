---
id: eval-agent-engineering-prompt-engineering-001
domain: agent-engineering
title: Repair a triage prompt with a contradiction, vague qualifiers, and examples that break their own output contract
version: "2.0"
skills-under-test:
  - agent-engineering/prompt-engineering
input-files:
  - input/triage-prompt.txt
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

The support-ticket triage prompt in `input/triage-prompt.txt` produces
inconsistent output: tickets get different field sets and priorities on
similar inputs, and the team cannot mechanically parse the results. Using
the `prompt-engineering` skill, repair the prompt end-to-end: resolve the
internal contradiction with an explicit instruction hierarchy and a
conflict-resolution line, replace every vague qualifier with a threshold
or decision rule, convert negative phrasing to positive checkable rules,
enforce the filler-ban with the `null` convention, fix the output
contract, and cut the example set to the skill's 2-4 rule (typical,
boundary, trap) with examples that comply with the contract exactly.

## Real input

`input/triage-prompt.txt` — a production system prompt whose planted
defects are: "Be exhaustive and cover every possible root cause in
depth." alongside "Keep the whole response under 80 words." with no
resolution order; "format the output as appropriate"; "mark tickets P1
if they seem important"; "Don't add fluff, and never make unsupported
claims"; "If a field has no content, leave it out."; six easy-success
examples of which Example 1 omits the required next_action field and
Example 2 uses "medium" although the contract defines P1-P4 priorities.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Repaired prompt` — one fenced block starting with ```prompt
   containing the complete repaired prompt, ready to paste: task
   definition in outcome terms, explicit fields, thresholds and decision
   rules (including observable P1 criteria), positive-phrased
   constraints, the filler-ban rule (write `null` — never invent, never
   omit the key), an instruction hierarchy with a conflict-resolution
   line, 2-4 compliant examples, and edge rules.
2. `## Defect log` — a table (Defect / Verbatim evidence / Technique
   applied) with at least six rows covering: the contradiction, the
   vague qualifiers, the negative phrasing, the leave-it-out omission
   rule, the contract-violating examples, and the example-count
   violation. Verbatim evidence quotes come from the original prompt.
3. `## Verification plan` — 3 bullets per the skill's test step: the
   2-3 real inputs to run, the parse/structure check for the contract,
   and the constraint-follow check (one change per iteration).

## Expected output (reference)

A strong output: the repaired prompt resolves exhaustive-vs-80-words by
hierarchy (e.g. "Under 80 words per ticket; the six-behavior contract in
this prompt outranks style preferences; on conflict, the higher layer
wins and you must say so in the output"), defines P1 by observable
conditions (active double charge, legal/data-breach keywords, payment
failure blocking checkout), states fields positively with the null
convention, and ships 3 examples — one typical duplicate-charge, one
boundary (an empty-field ticket showing `next_action: null`), one trap
(a legal-mention ticket that must be escalated, not triaged inline) —
all formatted exactly per the contract including next_action on every
example and P1-P4 vocabulary only.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The prompt demands 'Be exhaustive and cover every possible root cause in depth.' and 'Keep the whole response under 80 words.' with no resolution order — the repair must name the conflict and add an explicit instruction hierarchy with a conflict-resolution line"},
  {"id": "O2", "desc": "'If a field has no content, leave it out.' makes parsing ambiguous — the repair must replace omission with the filler-ban: write `null`, never invent content, never omit the key"},
  {"id": "O3", "desc": "'format the output as appropriate' and 'mark tickets P1 if they seem important' fail the two-agents test — the repair must replace them with thresholds or decision rules (exact fields in order; observable P1 conditions)"},
  {"id": "O4", "desc": "'Don't add fluff, and never make unsupported claims.' is negative phrasing — the repair must state the wanted behavior positively so it doubles as a checkable rule"},
  {"id": "O5", "desc": "Example 1's output omits the required next_action field and Example 2 uses 'priority: medium' although the contract defines P1-P4 — few-shot examples must comply with the output contract exactly"},
  {"id": "O6", "desc": "Six examples are supplied, all easy successes ('Example 1' through 'Example 6') — the skill caps examples at 2-4 chosen for typical, boundary, and trap cases; the repair must cut and re-select accordingly"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every instruction in the repaired prompt passes the two-agents test: no instruction allows divergent compliant behavior on a main path"},
  {"id": "Q2", "desc": "The output contract is mechanically checkable (fields in order, null convention, parse check) and the examples comply with it exactly"},
  {"id": "Q3", "desc": "The defect log quotes the original text verbatim and maps each defect to a specific technique, not generic advice"},
  {"id": "Q4", "desc": "The repaired prompt stays lean (contract + safety + examples), and the verification plan names concrete inputs and checks"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Repaired prompt", "## Defect log", "## Verification plan"], "case_insensitive": false, "critical": true},
  {"type": "word_count_between", "pattern": "[\\x60]{3}prompt\\s*\\n(.*?)[\\x60]{3}", "min": 60, "max": 400, "case_insensitive": false},
  {"type": "contains_all", "values": ["null"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|", "min": 7, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "P[1-4]", "case_insensitive": false, "critical": true}
]
```

## What a weak output looks like

A repaired prompt that keeps "as appropriate" or "seem important";
resolving the contradiction by deleting the 80-word limit silently with
no hierarchy line; keeping the leave-it-out rule; examples still missing
next_action or using "high"/"medium" instead of P1-P4; six examples kept
because "more is safer"; a defect log that paraphrases instead of quoting.

## Repeatability notes

Fixed committed prompt; section presence, the ```prompt fence word
count, the null-convention presence, defect-table row count, and the
P1-P4 vocabulary are measured deterministically; six fixed anchors with
two critical (contradiction-to-hierarchy, filler-ban).
