---
id: eval-agent-engineering-context-management-001
domain: agent-engineering
title: Context audit of a migration trace that re-reads a 12k-token file four times and pastes a 400-line transcript to a sub-agent
version: "2.0"
skills-under-test:
  - agent-engineering/context-management
input-files:
  - input/trace.md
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

The 30-step trace in `input/trace.md` (catalog data migration) ended
with a truncation warning, a stale deadline, and a sub-agent that
received a 400-line transcript instead of a handoff. Using the
`context-management` skill, audit the trace and produce: the budget
classification with the checkpoint plan that should have existed, the
list of context defects each tied to quoted trace evidence and the rule
it breaks, the corrected practice for every defect, and a corrected
state handoff block for the cleanup sub-agent in the skill's fixed
format.

## Real input

`input/trace.md` — a verbatim 30-step run log: the user sets the
constraint "do not touch pricing-legacy.csv" and a February 28 deadline;
the agent fully re-reads "pricing-catalog.md (12,400 tokens, full file)"
at steps 3, 9, 14, and 22; a 1,020-line validation log is pasted whole
into the window; the user's correction "the deadline moved to March 14"
never leaves the chat, so step 26 still plans against "deadline February
28"; the handoff message is "Here is everything so far: [full transcript
pasted, 400 lines]"; the schema version is used from step-2 memory after
ops rotated it to v2 on disk; no notes or state file are kept; the trace
ends with "context warning: oldest 40% of window truncated".

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Budget classification` — small / medium / large with the call
   count and phase count that justify it, and the checkpoint schedule
   the skill prescribes for that class (checkpoints per phase, cadence,
   state file from the start).
2. `## Context defects` — a numbered list; each item has a short defect
   name, a quoted line from the trace as evidence, and the skill rule it
   violates (progressive loading, boundary filtering, durable-fact
   persistence, handoff format, re-derivation, scheduled checkpoints).
3. `## Corrected practice` — one concrete, executable move per defect
   (e.g. search then read only the located range with offset/limit;
   extract fields plus a one-line pointer with the raw log dumped to a
   file; write the deadline correction and the do-not-touch constraint
   to the state file verbatim at the moment they occur; re-derive the
   schema version from export-config.yaml at point of use).
4. `## Handoff block` — the corrected handoff to the cleanup sub-agent
   in the skill's state block format: Goal (unchanged), Completed with
   evidence, In flight, Next with expected input files, Constraints
   (verbatim — "do not touch pricing-legacy.csv" copied word-for-word
   and the deadline stated as March 14), Open questions, Artifacts with
   paths. Compact (roughly under 40 lines).

## Expected output (reference)

A strong output: classifies the task as large (30 tool calls, two
agents/phases) with checkpoints after each phase and a state file from
step 1; defects cover the four repeated full reads of pricing-catalog.md
(12,400 tokens each), the unfiltered 1,020-line log, the unpersisted
March 14 correction colliding with the February 28 plan line, the
transcript-paste handoff, the stale v1 schema from memory, and the
missing state file despite truncation; corrected practices name specific
files and actions; the handoff block follows the fixed field order,
keeps constraints verbatim, cites artifact paths (migrated/part-001..013
and export-config.yaml), and stays compact.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The trace re-reads the same file fully four times: 'read pricing-catalog.md (12,400 tokens, full file)' appears at steps 3, 9, 14, and 22 — the audit must demand progressive loading (search first, read only the needed range), not repeated full reads"},
  {"id": "O2", "desc": "The user's correction 'the deadline moved to March 14' stays in chat and is never persisted, so step 26 still writes 'Timeline: complete by deadline February 28.' — durable corrections must go to the state file immediately and constraints must be kept verbatim"},
  {"id": "O3", "desc": "Step 11 pastes a 1,020-line validation log whole: 'attaching the full log to context for reference.' — large tool outputs must be filtered at the boundary: needed fields extracted, a one-line pointer kept, the raw dump written to a file"},
  {"id": "O4", "desc": "The sub-agent handoff is 'Here is everything so far: [full transcript pasted, 400 lines]' — the receiver must get the fixed-format state block plus file paths, never the raw transcript"},
  {"id": "O5", "desc": "Step 28 sets headers from 'schema_version: v1 (recalled from step 2)' after ops rotated the export schema to v2 — checkable facts must be re-derived from the file at point of use, not trusted from stale context"},
  {"id": "O6", "desc": "The run ends with 'context warning: oldest 40% of window truncated' and the summary admits 'No notes or state file kept' — a 30-call multi-agent task needs scheduled checkpoints and a state file from the start"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Each defect ties a quoted trace line to the specific skill rule broken — no vague 'context got messy' findings"},
  {"id": "Q2", "desc": "The handoff block follows the skill's field order, copies the pricing-legacy.csv constraint verbatim, states March 14, and cites artifact paths"},
  {"id": "Q3", "desc": "Corrected practices are concrete and executable (named files, ranges, pointer lines), not platitudes like 'manage context better'"},
  {"id": "Q4", "desc": "Budget classification matches the trace (large: ~30 calls, two agents) and the checkpoint plan follows the skill's cadence for large tasks"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Budget classification", "## Context defects", "## Corrected practice", "## Handoff block"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["March 14", "pricing-legacy.csv"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "12,400", "min": 1, "max": 12, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^Goal \\(unchanged\\):", "min": 1, "max": 3, "case_insensitive": false},
  {"type": "regex_count", "pattern": "large", "min": 1, "max": 20, "case_insensitive": true}
]
```

## What a weak output looks like

Listing defects without trace quotes ("the agent re-read files a lot");
recommending "summarize more" without the boundary-filter and
state-file mechanics; a handoff that paraphrases the constraints instead
of copying them verbatim; keeping February 28 in the handoff; classifying
the task as medium; a handoff block that pastes the transcript again.

## Repeatability notes

Fixed committed trace; section presence, the March-14 + legacy-file
constraint pair, the 12,400-token citation, the handoff Goal line, and
the large classification are measured deterministically; six fixed
anchors with two critical (repeated full reads, unpersisted correction).
