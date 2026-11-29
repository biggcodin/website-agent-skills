# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/task-planning
```markdown
---
name: task-planning
description: >-
  Decomposes complex engineering tasks into ordered, verifiable subtasks with
  dependencies, success criteria, and parallelization opportunities. Use when
  a task spans multiple steps or skills, when scope is unclear, or when work
  must be delegated to sub-agents.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: planning, decomposition, delegation
  related: tool-orchestration, agent-workflow-design, context-management
---

# Task Planning

This skill converts a task request into a written plan an agent can execute
and verify: a one-sentence outcome definition, a dependency graph, subtasks
sized to a single verifiable step each, explicit success criteria, and an
execution order that exploits parallelism. The plan is a revisable artifact —
every replanning trigger updates it in place rather than replacing it
silently.

## Purpose

- Fix what "done" means before any execution starts, in one auditable
  sentence.
- Make ordering and parallelization decisions explicit so dependent steps
  never race and independent steps never serialize unnecessarily.
- Enable delegation: every subtask is hand-off-ready with inputs, expected
  output, and success criteria attached.

## When to use

- The task spans multiple steps, files, tools, or skills.
- The user asks for a plan, breakdown, estimate, or roadmap.
- Work will be delegated to sub-agents or parallel workers.
- Scope is unclear and decomposition will expose the ambiguity.
- A previous attempt failed in a way that suggests the ordering was wrong.

## When not to use

- Single-step, single-file edits — execute directly.
- Pure question-answering or conversation with no artifacts.
- The request is already a valid plan (a list of verifiable steps) — review
  and tighten it instead of re-deriving from scratch.
- Pure exploration where the first step is "read X to find out what Y is" —
  run one orienting step, then plan with the findings in hand.

## Prerequisites

- The task request plus any constraints (deadlines, formats, forbidden
  actions).
- Workspace access to inventory what already exists (files, skills, prior
  artifacts).
- Alignment with the lifecycle in
  `../../../standards/agent-operation-standards.md` (orient, gather, plan,
  execute, verify, report).

## Procedure

1. **Define the outcome first.** Write one sentence: "Done means <artifact>
   exists at <location>, satisfies <criteria>, verified by <check>." If you
   cannot write this sentence, the task is underspecified — ask the user, or
   state your interpretation and continue with it flagged as an assumption.
2. **Inventory before decomposing.** List what already exists: files,
   reusable skills, prior outputs, constraints. Never plan to rebuild what
   the inventory shows is already there.
3. **Decompose with the single-verifiable-step rule.** A subtask is correct
   only if: (a) it completes in one sitting without needing new information
   mid-step, (b) it yields a checkable artifact or observable result, and
   (c) one skill or one class of tool suffices. If a step reads "do X and
   then check it", split the check into its own subtask.
4. **Build the dependency graph.** For each subtask record: ID, one-line
   name, what it consumes, what it produces. Text form suffices for small
   graphs; use mermaid for anything with branching:
   ```mermaid
   graph TD
     A[inventory inputs] --> B[draft module]
     A --> C[write tests]
     B --> D[integrate]
     C --> D
     D --> E[verify and report]
   ```
5. **Attach success criteria to every subtask.** Format: "PASS when
   <observable condition> — verified by <command/read/check>". Conditions
   must be observable to the agent, not opinions: "suite exits 0" passes;
   "looks good" fails.
6. **Mark parallelization.** Two subtasks are parallel-safe only if neither
   consumes the other's output AND they never write the same file. Annotate
   each subtask: `parallel-safe: yes/no — reason`.
7. **Order execution.** Take the topological order of the dependency graph.
   Within a level, run parallel-safe subtasks together (waves). Place each
   verification step immediately after the step it verifies, not only at the
   end.
8. **Write the plan document** using the format below and save it with the
   task's outputs (for example `PLAN.md` or the task tracking file).
9. **Execute or delegate.** Hand each subtask its plan section: goal,
   inputs, expected output format, success criteria, skill/tool to use.
10. **Replan on triggers, not on vibes.** When a trigger fires (see below),
    update the plan document in place and record what changed and why.

### Plan document format

```markdown
# Plan: <task name>
Outcome: done means <sentence from step 1>.
Constraints: <bullet list>.

## Subtasks
| ID | Subtask | Depends on | Parallel-safe | Success criteria | Skill/tool |
|----|---------|-----------|---------------|------------------|------------|
| S1 | ...     | —         | yes — no shared writes | PASS when ... | ... |

## Execution order
Wave 1 (parallel): S1, S2 → Wave 2: S3 → Wave 3: S4, S5 → Verify: S6

## Open assumptions
- <assumption> — validation: <how/when it gets checked>
```

### Replanning triggers

- A success criterion fails twice: the method is wrong, not the effort.
- A dependency's output does not fit the consumer's expected format.
- New information invalidates an assumption recorded in the plan.
- The user changes scope mid-task.
- Remaining effort estimate doubles versus the original plan.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Task has 1-2 steps | Skip the document; state steps in one line and execute |
| Subtask cannot start without unknown info | Insert a discovery subtask before it |
| Two subtasks write the same file | Serialize them or split the file scope |
| Success criterion is not observable | Rewrite until it is, else mark subtask blocked |
| Plan exceeds ~10 subtasks | Group into phases; detail phase 1, sketch the rest |
| User adds scope mid-task | Re-run steps 1-7 on the delta; diff against old plan |

## Verification

- Every subtask row has a non-empty success criterion containing an
  observable condition and a named verification method.
- The dependency graph has no cycles, and every subtask except the first
  declares at least one input.
- Walk the plan end-to-end: after the final subtask, the outcome sentence
  from step 1 is fully satisfied. If not, a subtask or criterion is missing.
- Nothing in the plan duplicates work the inventory (step 2) showed already
  exists.

## Failure handling

- Cannot write the outcome sentence: report the ambiguity with 2-3 candidate
  interpretations and ask the user to pick. Never plan against a silent
  guess.
- Decomposition yields only giant unbreakable subtasks: the task needs
  research first — insert a discovery subtask with its own mini-plan.
- Plan collapses mid-execution: preserve completed subtask outputs, mark the
  plan document with what failed and why, and switch to the `error-recovery`
  skill.

## Limitations

- Plans decay: anything beyond roughly 10 subtasks will need replanning, so
  do not over-invest in far-future detail.
- Effort/time estimates are out of scope; this skill covers sequencing and
  verifiability only.
- The dependency graph captures data flow, not wall-clock scheduling.

## Completion criteria

- Plan document exists containing outcome sentence, subtask table, execution
  order, and open assumptions.
- Each executed subtask shows a recorded pass/fail against its criterion.
- Any replanning is recorded in the document with a trigger and reason.
- The final report maps results back to the outcome sentence from step 1.

## References

- `../../../standards/agent-operation-standards.md` — task lifecycle and
  coordination rules this planning format feeds into.
- `../../../references/agent-skills-spec-summary.md` — how skills compose
  within a plan.

```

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

## Input

### File: input/existing-plan.md
```
# Draft plan — CRM migration (previous attempt, marked "needs work")

## Request being planned

Migrate the customer records from the old CRM export (customers-2023.csv,
48,113 rows) into the new CRM staging API, produce a reconciliation
report, and get ops sign-off. Deadline: end of sprint (10 working days).

## Inventory of what already exists (verified by the requester)

- scripts/validate_rows.py — row-validation utility, used in the last
  migration, checks row counts, required fields, and duplicate IDs.
  Confirmed still working.
- docs/crm-field-map.md — field mapping old-CRM → new-CRM, updated last
  month, confirmed current by the CRM team.
- Staging API sandbox access: token path secrets/staging-token, rate
  limit 50 requests/minute.
- customers-2023.csv — the source export, checksum verified.

## Draft plan from the previous attempt (verbatim)

Outcome: (not written yet — we will know done when we see it)

Subtasks:
- T1 | Build the importer, run it, and check the results look right | Depends on: — | parallel-safe: no
- T2 | Write the reconciliation report | Depends on: — | parallel-safe: yes
      (the report pulls the migrated counts from T1's output)
- T3 | Spot-check 10 random customers in the staging UI | Depends on: — | parallel-safe: yes
      (T3 can run anytime, even before T1.)
      Success criteria: spot checks pass.
- T4 | Draft the ops sign-off summary | Depends on: — | parallel-safe: yes
- T5 | Add the risk appendix to the sign-off summary | Depends on: — | parallel-safe: yes
      (T4 and T5 both write signoff.md)
- T6 | Write a new row-validation script for the migrated rows | Depends on: — | parallel-safe: yes

Execution order: "Do T1 through T6 in order; verify everything at the end."

Known gaps flagged by the previous planner: "success criteria are fuzzy
in places and the outcome sentence is missing, but the sequence is right
and we can start T1 immediately."

```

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

