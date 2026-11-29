---
id: eval-agent-engineering-task-planning-001
domain: agent-engineering
title: Rebuild a CRM-migration plan with merged build-and-verify steps, shared-file parallel tasks, and a duplicate of an existing validator
version: "2.0"
skills-under-test:
  - agent-engineering/task-planning
input-files:
  - input/existing-plan.md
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

The previous planning attempt for the CRM migration is recorded in
`input/existing-plan.md` and was flagged "needs work". Using the
`task-planning` skill, produce the corrected plan document in the
skill's exact format: write the outcome sentence first, respect the
inventory (do not rebuild what already exists), decompose by the
single-verifiable-step rule, attach observable PASS criteria with named
verification methods to every subtask, build an acyclic dependency graph
that records what each subtask consumes, fix the parallel-safety
annotations (no shared writes), place verification immediately after the
step it verifies, and order execution in waves.

## Real input

`input/existing-plan.md` — the request (migrate customers-2023.csv,
48,113 rows, into the new CRM staging API, produce a reconciliation
report, get ops sign-off, 10 working days), an inventory confirming
scripts/validate_rows.py and docs/crm-field-map.md already exist, and a
draft plan whose planted defects are: no outcome sentence ("not written
yet"); T1 merges "Build the importer, run it, and check the results look
right" with no observable criterion; T2 declares no dependency while
consuming T1's output; T3 claims it "can run anytime, even before T1"
while needing migrated data and "spot checks pass" as its criterion; T4
and T5 both marked parallel-safe: yes while both writing signoff.md; T6
plans "Write a new row-validation script" although validate_rows.py
exists; verification deferred to "verify everything at the end".

## Required output

A Markdown plan document with exactly these parts, in this order:

1. `# Plan: <name>` followed by `Outcome:` — one sentence of the form
   "done means <artifact> exists at <location>, satisfies <criteria>,
   verified by <check>" — and `Constraints:` bullets from the request.
2. `## Subtasks` — a table with columns ID / Subtask / Depends on /
   Parallel-safe / Success criteria / Skill-tool. Every row's Success
   criteria cell uses the format "PASS when <observable condition> —
   verified by <method>". Build and check steps are split (the run and
   its validation are separate subtasks). No subtask rebuilds
   validate_rows.py or crm-field-map.md. Each non-first subtask declares
   at least one input it consumes. T4/T5 no longer share a write.
3. `## Execution order` — waves in topological order, parallel-safe
   subtasks batched within a wave, and each verification step placed
   immediately after the step it verifies (not deferred to the end).
4. `## Open assumptions` — assumptions with a validation note each.

## Expected output (reference)

A strong output: Outcome sentence names the reconciliation report plus
sign-off at a path with row-count and duplicate checks via
validate_rows.py; subtasks include mapping confirmation (reusing
crm-field-map.md), importer build, import run, per-batch validation
(validate_rows.py on staging counts), reconciliation report, spot-check
with an observable criterion ("10 sampled IDs match source rows —
verified by compare script output"), and sign-off summary assembled
serially (T4 then T5 or a split file scope); every criterion is
observable with a named method; dependencies record real consumption;
waves batch only non-writing, independent work; verification sits
adjacent to its step; assumptions cover rate limits and staging token
availability with validation notes.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The draft has no outcome sentence ('Outcome: (not written yet — we will know done when we see it)') — the rebuilt plan must open with 'Outcome: done means <artifact> at <location>, satisfies <criteria>, verified by <check>'"},
  {"id": "O2", "desc": "T1 merges build, run, and check ('Build the importer, run it, and check the results look right') and its criterion 'look right' is an opinion — the single-verifiable-step rule requires the check split into its own subtask and every criterion observable with a named verification method"},
  {"id": "O3", "desc": "T4 and T5 are both marked 'parallel-safe: yes' while the draft admits '(T4 and T5 both write signoff.md)' — parallel-safe requires no shared writes; the fix must serialize them or split the file scope"},
  {"id": "O4", "desc": "T6 plans 'Write a new row-validation script' although the inventory confirms 'scripts/validate_rows.py — row-validation utility... Confirmed still working' — the inventory rule forbids rebuilding what already exists"},
  {"id": "O5", "desc": "T2 declares 'Depends on: —' while consuming T1's output, and T3 claims it 'can run anytime, even before T1.' while needing migrated data — the dependency graph must record real consumption and order topologically"},
  {"id": "O6", "desc": "The draft defers all checking: 'Do T1 through T6 in order; verify everything at the end.' — verification steps belong immediately after the step they verify, inside the waves"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every subtask row has a non-empty criterion of the form 'PASS when <observable> — verified by <method>'; no criterion is an opinion"},
  {"id": "Q2", "desc": "The dependency graph is acyclic; every subtask except the first declares at least one input"},
  {"id": "Q3", "desc": "Parallel-safety annotations are correct (no shared writes, no consumed-output races) and waves exploit real parallelism without inventing false concurrency"},
  {"id": "Q4", "desc": "The plan stays within roughly 10 subtasks, reuses inventory items by name, and lists open assumptions with validation"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?m)^Outcome:", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "PASS when", "min": 5, "max": 30, "case_insensitive": true, "critical": true},
  {"type": "contains_all", "values": ["## Subtasks", "## Execution order", "## Open assumptions"], "case_insensitive": false},
  {"type": "regex_count", "pattern": "validate_rows\\.py", "min": 1, "max": 10, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^\\|", "min": 6, "max": 40, "case_insensitive": false}
]
```

## What a weak output looks like

An outcome sentence with "good" or "solid" in it; a single mega-subtask
"migrate and verify the data"; T4/T5 still both writing signoff.md in
the same wave; a new validation script "for safety"; spot-check criterion
"spot checks pass"; verification collected in a final wave only;
dependencies left as dashes everywhere.

## Repeatability notes

Fixed committed draft plan; the Outcome line, PASS-when criterion count,
section presence, validate_rows.py reuse, and table rows are measured
deterministically; six fixed anchors with two critical (outcome-first,
single-verifiable-step).
