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
   e. After fan-in, re-run an integrated verification on the merged
      result (full test suite or the workflow's end-to-end check) —
      per-part validation does not prove the parts compose [step
      re-expressed from obra/superpowers dispatching-parallel-agents,
      MIT].
   f. Each commitment-producing phase gets an independent check (fresh
      reviewer or mechanical check, sized to the risk) — the producing
      agent's self-review never replaces it [review-gate method
      re-expressed from obra/superpowers subagent-driven-development,
      MIT].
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
