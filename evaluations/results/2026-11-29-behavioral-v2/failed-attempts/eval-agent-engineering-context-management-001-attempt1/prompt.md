# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/context-management
```markdown
---
name: context-management
description: >-
  Manages the agent's context window as a budget: load information
  progressively, summarize at checkpoints, hand off state between phases in
  a fixed format, persist durable facts to files, and keep irrelevant tool
  output out of context. Use when tasks are long, context feels crowded or
  truncated, or state must survive across phases or sub-agents.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: context, summarization, state-handoff
  related: skill-selection, agent-workflow-design, task-planning
---

# Context Management

This skill treats the context window as a finite budget to be spent
deliberately: load material only when the current step needs it, compress at
defined checkpoints, move durable state into files rather than keeping it in
the window, and hand off between phases with a compact, fixed-format state
block. The goal is that the agent at step N still has the instructions and
facts it needs for step N — not the exhaust of steps 1..N-1.

## Purpose

- Prevent context exhaustion and silent truncation on long tasks.
- Keep the window dominated by what is *actionable now*, not by history.
- Make state transferable across phases, sub-agents, and sessions via a
  standard handoff format.

## When to use

- Long multi-step tasks (more than ~10 tool calls or more than one phase).
- Context is filling: earlier content is being truncated or the agent
  "forgets" earlier constraints.
- Work passes between phases or sub-agents that do not share a window.
- Tool calls return large outputs (file dumps, logs, search results) that
  are mostly irrelevant.

## When not to use

- Short tasks that fit comfortably in context — do not add overhead.
- Situations where the full history is itself the deliverable (e.g. writing
  a chronological log).
- Designing multi-agent topology — that is `agent-workflow-design`, which
  uses this skill inside each worker.

## Prerequisites

- A writable workspace for state files (working notes, handoff documents).
- Awareness of the current task's phases and their information needs.
- The progressive-disclosure rule from
  `../../../standards/agent-operation-standards.md` (catalog first, full
  skill only when activated).

## Procedure

1. **Estimate the budget before starting.** Classify the task: small (< 10
   calls), medium (10-30), large (> 30 or multi-phase). Small: run
   directly, skip checkpoints. Medium: plan one mid-task checkpoint. Large:
   plan a checkpoint after every phase and a state file from the start.
2. **Load progressively — never front-load.** Order of loading:
   a. Task instructions and constraints (always).
   b. The active SKILL.md procedure (when activated).
   c. Specific references only when the current step names them.
   d. Data files only the sections needed; read with offset/limit for big
      files, search to locate before reading.
   Keep the catalog in mind instead of ingesting it: descriptions are for
   routing, bodies are for execution.
3. **Filter tool output at the boundary.** When a tool returns a large
   result: extract the fields the task needs, note the rest one-line
   ("search returned 40 hits; 3 relevant: ..."), and discard the rest. Raw
   dumps go to a file if they may be needed later, never into the window
   "just in case".
4. **Persist durable facts immediately.** Anything that must survive
   truncation gets written to disk as soon as it is established:
   decisions, file paths created, credentials-adjacent configuration
   (never actual secrets), success criteria, user corrections. Format: a
   `NOTES.md` (or task file) with dated, append-only entries.
5. **Checkpoint on schedule.** At each planned checkpoint (or every ~15
   calls on large tasks):
   a. Write a summary block: goal, completed steps with evidence, current
      step, next steps, open questions.
   b. Compress history: replace prior detailed back-and-forth in your
      working memory with this summary; keep verbatim only constraints and
      success criteria.
   c. Verify the summary against the state file — the file is the source of
      truth, the summary is a view of it.
6. **Hand off between phases with the state block format** (below). The
   receiving phase or sub-agent gets the block plus file paths, not the
   raw history.
7. **Choose retrieval over memory when facts are checkable.** If a fact can
   be re-derived cheaply (a file's content, a command's output, a config
   value), do not memorize it — re-derive at point of use and cite the
   source. Reserve context for non-derivable state: user intent, decisions,
   in-flight reasoning.
8. **Watch for pollution and correct it.** Signs: repeated large outputs,
   stale content contradicted by newer reads, tangents unrelated to the
   outcome sentence. On detection: stop, restate the current goal and
   constraints verbatim, re-derive needed facts from files, and continue.

### State handoff format

```markdown
# Handoff: <phase A> → <phase B> (date)
Goal (unchanged): <outcome sentence>
Completed: <step — evidence — artifact path>
In flight: <step — exact state, e.g. "file X written, tests not run">
Next: <first action for receiver, with expected input files>
Constraints (verbatim): <copy, do not paraphrase>
Open questions: <q1 — default assumption if unanswered>
Artifacts: <path list with one-line descriptions>
```

Rules: under ~40 lines; constraints copied verbatim, never paraphrased;
every claim backed by an artifact path or evidence line.

### File vs context decision table

| Fact kind | Where it goes |
|-----------|---------------|
| Durable decisions, corrections, success criteria | State file immediately |
| Current step's working data | Context |
| Large raw output possibly needed later | File; context keeps a one-line pointer |
| Checkable facts (paths, configs, versions) | Re-derive at point of use |
| User intent and preferences | Context AND state file |

## Decision guidance

| Situation | Action |
|-----------|--------|
| Tool returned 1000 lines, ~20 relevant | Extract to notes/file; keep pointer line in context |
| About to read a large file fully | Search first; read only the located range |
| Context feels crowded mid-task | Run an off-schedule checkpoint; drop stale content |
| A constraint was stated early | Copy it into the state file verbatim; restate at each checkpoint |
| Sub-agent asks for "everything so far" | Send the handoff block + paths, not the transcript |
| Uncertain whether a fact is still true | Re-derive it; do not trust stale context |

## Verification

- The state file exists for medium/large tasks and is newer than the last
  completed phase.
- The latest handoff (or checkpoint) block contains: goal, completed with
  evidence, next action, verbatim constraints, artifact paths.
- Spot-check: every fact in the current summary is either re-derivable from
  a cited file or marked as assumption.
- No secret values appear in the state file or handoff.

## Failure handling

- Truncation already occurred and content was lost: rebuild from the state
  file and artifacts; re-read any file whose content is now uncertain;
  report what was reconstructed.
- State file and summary disagree: the file wins; fix the summary; if the
  file itself is suspect, re-derive from artifacts on disk.
- No state file exists and history is lost: stop, tell the user which
  results are unverified, and re-run the affected verifiable steps rather
  than guessing.

## Limitations

- Summaries always lose detail; anything lost must be recoverable from
  files, which is why step 4 precedes step 5.
- Checkpoint overhead is wasted on small tasks — calibrate to task size.
- Context windows differ across runtimes; thresholds here are heuristic,
  based on call counts, not tokens.

## Completion criteria

- Final deliverable is complete AND the state file records each phase's
  evidence trail.
- The final summary was built from the state file, not from faded memory.
- Handoff blocks (if any) exist for every phase boundary.
- Report notes any information that was reconstructed after loss.

## References

- `../../../standards/agent-operation-standards.md` — progressive
  disclosure and context discipline rules extended by this skill.
- `../../../references/agent-skills-spec-summary.md` — why skill bodies
  load on demand rather than up front.

```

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

## Input

### File: input/trace.md
```
# Agent trace — catalog data migration (run 2025-02-10)

Task: migrate the product catalog into the new `migrated/` store, using
export-config.yaml for the schema. Full trace below, verbatim.

Step 1 (user): "Deadline is February 28. Also: do not touch pricing-legacy.csv — it feeds the legacy reports."
Step 2: read export-config.yaml → agent notes "schema_version: v1 (memorized for later)".
Step 3: read pricing-catalog.md (12,400 tokens, full file) — agent notes "big file, will need this a lot".
Step 4: write migrated/part-001.json (14 records) — ok.
Step 5: validate migrated/part-001.json — 0 errors.
Step 6: write migrated/part-002.json (16 records) — ok.
Step 7: write migrated/part-003.json (15 records) — ok.
Step 8: agent pauses: "context is getting heavy, continuing anyway".
Step 9: read pricing-catalog.md (12,400 tokens, full file) — agent notes "re-reading to refresh where I was".
Step 10: write migrated/part-004.json (17 records) — ok.
Step 11: tool returns validation log (1,020 lines). Agent: "attaching the full log to context for reference."
Step 12: write migrated/part-005.json (12 records) — ok.
Step 13: write migrated/part-006.json (14 records) — ok.
Step 14: read pricing-catalog.md (12,400 tokens, full file) — agent notes "making sure I have the section list".
Step 15: write migrated/part-007.json (16 records) — ok.
Step 16: write migrated/part-008.json (13 records) — ok.
Step 17 (user): "Actually the deadline moved to March 14." — acknowledged in chat; not written anywhere.
Step 18: write migrated/part-009.json (18 records) — ok.
Step 19: write migrated/part-010.json (15 records) — ok.
Step 20 (external): ops rotated the export schema to v2 in export-config.yaml (change logged 10:41).
Step 21: write migrated/part-011.json (16 records) — ok.
Step 22: read pricing-catalog.md (12,400 tokens, full file) — agent notes "one more pass over the intro sections".
Step 23: write migrated/part-012.json (14 records) — ok.
Step 24: handoff to cleanup sub-agent — message: "Here is everything so far: [full transcript pasted, 400 lines]". No summary, no file paths.
Step 25: cleanup sub-agent starts work from the pasted transcript.
Step 26: agent writes migration plan header: "Timeline: complete by deadline February 28."
Step 27: agent asks sub-agent for progress; sub-agent repeats two completed steps from memory of the transcript.
Step 28: agent sets export headers using schema_version: v1 (recalled from step 2) — does not re-read export-config.yaml.
Step 29: write migrated/part-013.json (17 records) — ok.
Step 30: summary written: "files written: migrated/part-001..013.json (206 records)". No notes or state file kept anywhere; no checkpoint summaries were written at any point.

End of trace: context warning: oldest 40% of window truncated; steps 1-8 details no longer retrievable.

```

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

