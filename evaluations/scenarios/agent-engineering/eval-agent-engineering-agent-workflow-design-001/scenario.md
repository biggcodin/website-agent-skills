---
id: eval-agent-engineering-agent-workflow-design-001
domain: agent-engineering
title: Redesign a content-refresh pipeline with shared-file fan-out, contractless handoffs, and a checkpoint on a folder name
version: "2.0"
skills-under-test:
  - agent-engineering/agent-workflow-design
input-files:
  - input/pipeline-spec.md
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

The quarterly content-refresh pipeline in `input/pipeline-spec.md` keeps
producing inconsistent runs: researchers overwrite each other's findings,
the drafter receives nothing checkable, a human is asked to approve a
folder name, and production publishes with no human in the loop. Using
the `agent-workflow-design` skill, redesign the pipeline as a workflow
document another agent could run: phases with artifact contracts and PASS
checks, gates with decider and branches, self-contained fan-out briefs to
fresh contexts, an aggregation procedure that deduplicates and resolves,
human checkpoints only where decisions are irreversible or externally
visible, and a dry-run walk.

## Real input

`input/pipeline-spec.md` — a 5-phase draft spec whose planted defects
are: three researchers all appending to one shared `findings.md`; a
one-line research brief ("look at the docs and tell us what is outdated")
with no paths or output format; a contractless Phase 1→2 handoff; a gate
that only says "if quality seems fine, continue"; a human checkpoint on
the temporary folder name while the production publish has none; a
reviewer fed a 3,000-line Slack transcript; an aggregation rule of
"include both versions so readers can choose"; and no dry run planned.

## Required output

A Markdown workflow document with exactly these sections, in this order:

1. `# Workflow: <name>` followed by `Outcome:` — one sentence of the
   form "The workflow succeeds when <final artifact> exists, verified by
   <check>."
2. `## Phases` — a table (# / Phase / Goal / Agent-skills / Emits
   (contract)) where every Emits cell names an artifact at a path with
   required fields and a PASS check the receiving phase can run.
3. `## Gates` — a table (After phase / Condition / Decider / Branches)
   with at least two gates: one decidable by the agent from a written
   rule, and one before the production publish.
4. `## Fan-out (phase 1)` — units, worker count with fresh contexts, and
   a self-contained brief template: goal, input paths, required skills,
   output format = the phase contract, constraints. Each worker writes
   its own artifact; no shared writes.
5. `## Aggregation (phase 2)` — the ordered procedure validate → dedup →
   resolve → cite: contract rejection handling, the dedup rule for
   overlapping findings with producer citations, the rule for
   contradictions (evidence strength, then gate), and the citation rule.
6. `## Human checkpoints` — only checkpoints that map to irreversible,
   externally visible, or unjudgeable decisions; the publish checkpoint
   presents options with trade-offs and an irreversibility statement;
   the folder-name approval is converted to an agent-by-rule gate or
   dropped.
7. `## Dry-run` — 2-3 concrete walk-through statements: a sample input
   through a contract check, a gate branch, and two disagreeing workers
   at aggregation.

## Expected output (reference)

A strong output: Phase 1 fans out 3 researchers with per-worker
artifacts (e.g. `findings/researcher-1.json` with fields page, issue,
evidence, severity and a PASS check for schema validity); the Phase 2
contract names the merged, deduplicated findings file with required
fields and a count check; gates include "research coverage < N pages"
(decider: agent by rule; branches: re-dispatch / proceed) and "staging
build verified" before publish (decider: human; branches: approve /
fix-list); the reviewer brief names file paths and the review rubric,
not the Slack transcript; aggregation deduplicates same page+issue
entries keeping the more precise wording with "found by W1, W3" and
routes unresolved contradictions to a gate; human checkpoints list only
the publish with options + irreversibility; dry-run walks a concrete
page through all of it.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The spec has all three researchers appending to one file: 'Each researcher writes its findings directly into shared file `findings.md` (append mode)' — the redesign must give every worker its own output artifact and merge only at aggregation"},
  {"id": "O2", "desc": "The Phase 1→2 handoff has no contract: 'Phase 2 picks up what Phase 1 found and drafts updates' names no artifact, path, fields, or PASS check — every phase boundary in the redesign needs a written contract the receiver can validate and reject"},
  {"id": "O3", "desc": "'A human approves the temporary folder name before Phase 3.' is a rubber-stamp checkpoint while 'Phase 5 publishes all refreshed pages to production.' has none — the redesign must move the human checkpoint to the irreversible/externally visible publish and demote the folder name to an agent rule"},
  {"id": "O4", "desc": "The only gate is 'After drafting: if quality seems fine, continue to review.' — no decider, no branches; every gate in the redesign must state condition, decider (agent-by-rule vs human), and two or more branches"},
  {"id": "O5", "desc": "Worker briefs are not self-contained: the research brief is 'look at the docs and tell us what is outdated.' and the reviewer 'receives the full Slack thread history for context' — fresh-context workers need path-based briefs with goal, inputs, skills, and output format"},
  {"id": "O6", "desc": "Aggregation says 'if two researchers disagree, include both versions so readers can choose.' — the redesign must deduplicate overlapping findings to one cited entry and resolve contradictions by evidence strength or escalate them to a gate"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every Emits (contract) cell contains artifact + path + required fields + a PASS check; contracts are concrete enough to validate mechanically"},
  {"id": "Q2", "desc": "Gates are decidable as written (conditions observable, branches name both outcomes); the publish checkpoint presents options with trade-offs and an irreversibility statement"},
  {"id": "Q3", "desc": "Fan-out briefs are genuinely self-contained (named paths, no transcripts) and the aggregation procedure covers duplicates, contradictions, and contract rejections — all three paths written down"},
  {"id": "Q4", "desc": "The document is executable without re-deriving the design, and the dry-run section walks a concrete example through contract, gate, and disagreement handling"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Phases", "## Gates", "## Fan-out", "## Aggregation", "## Human checkpoints", "## Dry-run"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|", "min": 6, "max": 60, "case_insensitive": false},
  {"type": "contains_any", "values": ["PASS check", "PASS:", "PASS when", "PASS check:"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "publish", "min": 1, "max": 20, "case_insensitive": true},
  {"type": "regex_count", "pattern": "fresh context", "min": 1, "max": 10, "case_insensitive": true}
]
```

## What a weak output looks like

Keeping the shared findings.md with a note "be careful not to overwrite";
contracts reduced to prose ("Phase 2 gets the findings"); a human
checkpoint kept on the folder name "to be safe"; a publish gate decided
by the agent; aggregation that keeps both versions of every disputed
finding; no dry-run section.

## Repeatability notes

Fixed committed spec; section presence, table rows, PASS-check vocabulary,
publish mention, and the fresh-context phrase are measured
deterministically; six fixed anchors with two critical (shared-write
fan-out, checkpoint placement).
