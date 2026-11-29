# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/agent-workflow-design
```markdown
---
name: agent-workflow-design
description: >-
  Designs multi-phase agent workflows: phase decomposition, artifact
  contracts between phases, decision gates, fan-out/fan-in parallel workers
  with fresh contexts, aggregation with deduplication, and human-in-the-loop
  checkpoints. Use when a task needs multiple coordinated agents or phases,
  when results must be merged from parallel workers, or when a pipeline
  keeps producing inconsistent artifacts.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: workflow, phases, fan-out
  related: task-planning, agent-evaluation, context-management
---

# Agent Workflow Design

This skill designs the architecture of multi-phase, multi-agent work: what
phases exist, what artifact each phase must emit (its contract), where
decision gates go, when to fan out to parallel workers with fresh contexts,
how to aggregate and deduplicate their findings, and where a human must
approve before work continues. The deliverable is a workflow document that
another agent can run without re-deriving the design.

## Purpose

- Turn one large task into phases with explicit handoffs, so failures are
  isolated to a phase rather than poisoning the whole run.
- Get real speedups from parallel workers without merge chaos, via fresh
  contexts and precise aggregation.
- Place human checkpoints where irreversible or high-stakes decisions
  happen, and nowhere else.

## When to use

- The task naturally splits into phases with different information needs
  (e.g. research → draft → review → finalize).
- Multiple independent units of work can run simultaneously.
- Results from several sources/agents must be merged and deduplicated.
- Some step is irreversible (deploy, publish, mass delete) or ambiguous
  enough to need human approval.

## When not to use

- Single-agent tasks that fit one skill — no workflow needed.
- Two subtasks that merely share a file but are otherwise trivial — use
  `task-planning` sequencing instead.
- The user asked for a simple ordered checklist of their own steps — follow
  it; do not impose an architecture.

## Prerequisites

- A task-level outcome definition (from `task-planning` if available).
- Known agent capabilities: what tools/skills each worker can access.
- The coordination rules in
  `../../../standards/agent-operation-standards.md` (independent streams in
  parallel, each sub-task gets goal/inputs/skills/output format, aggregators
  deduplicate and cite sources).

## Procedure

1. **Define the workflow outcome and its final artifact.** One sentence:
   "The workflow succeeds when <final artifact> exists, verified by
   <check>." Everything downstream serves this.
2. **Design phases around information needs.** Each phase gets: name, goal,
   inputs, outputs, and the skill(s) its agent should run. Split phases
   when: information needs differ sharply (research vs writing vs
   verifying), or when one phase's output should be checkable before the
   next begins. Merge phases when the handoff artifact would just be a
   copy of working memory.
3. **Write an artifact contract for every phase boundary.** Format:
   "Phase A emits `<artifact>` at `<path>`: must contain <required fields>,
   format <schema>, PASS check <verification>". The consumer phase must be
   able to validate the contract on receipt and reject it if violated —
   rejection is a normal control-flow event, not an error.
4. **Insert decision gates.** A gate goes after any phase that: produces a
   commitment (scope, architecture, budget), is irreversible downstream, or
   resolves an ambiguity others depend on. Gate format: condition to
   evaluate, who decides (agent by rule vs human), and the two+ branches.
   Gates the agent can decide by written rule are not human checkpoints.
5. **Design fan-out for independent units.** Fan out when units are
   independent (no shared writes, no data dependency) and each is meaty
   enough to justify a worker. Per worker, issue a self-contained brief:
   goal, inputs (paths, not transcripts), required skills, output format =
   the phase contract, and constraints. Every worker gets a **fresh
   context** — the brief is their entire world.
6. **Design fan-in and aggregation.** The aggregator:
   a. Validates each worker's output against the phase contract; rejected
      outputs go back for one rework round with the violation stated.
   b. Deduplicates overlapping findings (same file/issue/claim = one entry;
      keep the more precise wording, note "found by W1, W3").
   c. Resolves contradictions by evidence strength, then by the instruction
      hierarchy; unresolved contradictions go to the next gate.
   d. Cites the producing worker for every retained finding.
7. **Place human-in-the-loop checkpoints.** Required before: any
   irreversible or externally visible action (deploy, publish, delete,
   send), any commitment the workflow cannot undo, any gate whose rule the
   agent cannot evaluate. Checkpoint format: present options with
   trade-offs and a recommendation, action-target-irreversibility for
   destructive steps. Everything else runs autonomously.
8. **Document the workflow** in the standard format (below) and store it
   with the task.
9. **Dry-run the design.** Walk each phase with a concrete example input:
   does the contract validate? Does the gate branch? Does the aggregator
   handle two workers disagreeing? Fix the design, not the future run.

### Workflow document format

```markdown
# Workflow: <name>
Outcome: <sentence from step 1>
## Phases
| # | Phase | Goal | Agent/skills | Emits (contract) |
|---|-------|------|--------------|------------------|
| 1 | research | ... | skill X | findings.json: fields ..., check ... |
## Gates
| After phase | Condition | Decider | Branches |
|---|---|---|---|
| 1 | coverage < 3 sources | human | re-research / proceed |
## Fan-out (phase 2)
Units: per-section docs brief; workers: 4 fresh contexts; brief template: <link/inline>
## Aggregation (phase 3)
Validate → dedup → resolve → cite
## Human checkpoints
- Before phase 5 (deploy): options + irreversibility statement
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| Phase output is just "we discussed X" | No real artifact — redesign the contract or merge the phase |
| Two workers would write the same file | Split file scope or serialize through a merge phase |
| Worker output repeatedly fails contract | Fix the brief (usually under-specified), one rework round, then escalate |
| Unit of work takes < one serial step | Not worth a worker; batch it into the aggregator phase |
| Gate could be decided by a written rule | Make it an agent gate; reserve humans for irreversibility and judgment |
| Workflow exceeds ~6 phases | Group into stages; design stage 1 in full detail |

## Verification

- Every phase boundary has a written contract with a PASS check the
  receiver can run.
- Every fan-out brief is self-contained: a fresh-context worker receiving
  only the brief could execute it (test: does the brief name all input
  paths?).
- Aggregation procedure handles: duplicates, contradictions, and contract
  rejections — all three paths written down.
- Every human checkpoint maps to an irreversible, externally visible, or
  unjudgeable decision; no rubber-stamp checkpoints remain.
- Dry-run walk completed with a concrete example through every gate.

## Failure handling

- Contract violations at fan-in: reject with the specific violated clause;
  one rework round; if it fails again, route to the gate with both
  versions and let the decider choose.
- Worker stalls or produces nothing: re-dispatch with a tightened brief
  once, then reallocate the unit to another worker or run it serially.
- Aggregator overloaded by conflicting findings: split aggregation into
  per-topic sub-aggregations, then a final merge pass.
- Workflow outcome becomes unreachable mid-run: stop at the nearest gate,
  preserve all contract-valid artifacts, report state and options to the
  human.

## Limitations

- Fresh-context workers lose shared intuition; anything they need must be
  in the brief or in files — design briefs accordingly.
- Aggregation quality bounds the whole workflow: garbage in any worker
  still needs active dedup/resolution, not silent merging.
- The design is only as good as its dry-run; untested gate branches are
  the most common runtime failure.

## Completion criteria

- Workflow document exists with phases, contracts, gates, fan-out plan,
  aggregation procedure, and checkpoints.
- Every phase run emitted a contract-valid artifact or a documented
  rejection/rework.
- Aggregated results are deduplicated with per-finding source citations.
- All human checkpoints were actually honored — no irreversible action
  bypassed a checkpoint.

## References

- `../../../standards/agent-operation-standards.md` — coordination,
  aggregation, and destructive-action rules this architecture implements.
- `../../../references/agent-skills-spec-summary.md` — skill activation
  semantics used when assigning skills to phases.

```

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

## Input

### File: input/pipeline-spec.md
```
# Quarterly content-refresh pipeline — working spec v0.3 (draft)

Owner: Content platform team
Status: proposed, not yet reviewed
Scope: refresh the 140 pages of product documentation each quarter —
find outdated sections, rewrite them, review, publish.

## Phases (as currently sketched)

### Phase 1 — Research
Three researcher agents run in parallel over the docs corpus.
Brief for each researcher: "look at the docs and tell us what is outdated."
Each researcher writes its findings directly into shared file `findings.md` (append mode).
We give all three the same one-line brief and assume they will figure out
the output format themselves.

### Phase 2 — Draft
Phase 2 picks up what Phase 1 found and drafts updates.
One drafter agent; it reads `findings.md` and edits the page files.
No artifact or format is specified for the research-to-draft handoff; the
drafter "just reads what is there".

### Gate (after drafting)
After drafting: if quality seems fine, continue to review.

### Phase 3 — Review
Reviewer agent checks the drafted pages.
The reviewer receives the full Slack thread history for context (about
3,000 lines) so it "knows the discussion". No other inputs are listed.

### Checkpoint
A human approves the temporary folder name before Phase 3.

### Phase 4 — Staging build
Build the staging site from the reviewed pages.

### Phase 5 — Publish
Phase 5 publishes all refreshed pages to production.
No approval step is planned before this; the pipeline "just runs through".

## Notes

- Merging: after Phase 1 we combine the three researchers' outputs; if two researchers disagree, include both versions so readers can choose.
- Acceptance checks: none written for any phase output. The reviewers
  "know good docs when they see it".
- Testing the design: We will fix issues when they appear in the first
  real run.
- Why shared findings.md: "simpler than three files, and the drafter
  reads one file instead of three".

```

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

