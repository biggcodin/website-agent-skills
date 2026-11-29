# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/prompt-engineering
```markdown
---
name: prompt-engineering
description: >-
  Designs instructions for agents and LLMs: specificity techniques, output
  format contracts, constraint phrasing that favors positive rules, layered
  instruction hierarchies, few-shot example selection, and anti-pattern
  checks. Use when writing or repairing system prompts, agent briefs, skill
  procedures, or sub-agent task instructions that produce inconsistent
  output.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: prompts, instructions, few-shot
  related: skill-selection, agent-evaluation, context-management
---

# Prompt Engineering

This skill turns fuzzy instructions into prompts that produce consistent,
checkable agent behavior: concrete task definitions, enforceable output
format contracts, positively-phrased constraints, a layered instruction
hierarchy that resolves conflicts deterministically, and few-shot examples
chosen to teach the hard cases. Deep pattern library lives in
`references/prompt-patterns.md` (linked below); this file is the working
procedure.

## Purpose

- Make agent output predictable enough to verify mechanically.
- Eliminate the three most common instruction defects: vagueness,
  contradictions, and over-constraining.
- Give conflicting instructions a deterministic resolution order instead of
  hoping the model guesses right.

## When to use

- Writing a system prompt, agent brief, sub-agent task instruction, or a
  skill's procedure text.
- An existing prompt yields inconsistent formats, ignored constraints, or
  hallucinated details.
- Two instructions in a prompt conflict and behavior is unpredictable.
- Porting a prompt to a new model or agent runtime.

## When not to use

- One-shot conversational answers with no reproducibility requirement —
  just ask.
- Evaluating whether a prompt works — build the golden set and run
  `agent-evaluation` instead; this skill writes, that one measures.
- Tuning model parameters or choosing a model — out of scope.

## Prerequisites

- The task the prompt must accomplish, with its expected artifacts.
- Any pre-existing layers: platform/system rules, standards files, runtime
  defaults the prompt will sit inside.
- The spec conventions in `../../../references/agent-skills-spec-summary.md`
  when the prompt is a skill's SKILL.md.

## Procedure

1. **Write the task definition in outcome terms.** One sentence: "Given
   <inputs>, produce <artifact> that <checkable property>." If the sentence
   contains "good", "appropriate", "nice", or "as needed", it is not done —
   replace each with an observable property or a threshold.
2. **Apply the specificity pass.** For every instruction, ask: could two
   reasonable agents do different things and both claim compliance? If yes,
   tighten it using the techniques in the patterns file:
   - Replace adjectives with thresholds or examples ("concise" → "≤ 120
     words per section").
   - Replace "as appropriate" with a decision rule ("if input > 500 lines,
     summarize; else include verbatim").
   - Name the objects: exact file paths, exact section names, exact field
     lists, not "relevant files".
3. **Define the output format contract.** Specify the exact structure the
   output must have: sections/fields in order, required vs optional, what
   goes in each, and a parse check ("output must be valid YAML with keys X,
   Y, Z"). Add a filler-ban rule: "If a field has no content, write
   `null` — never invent content, never omit the key." Contracts exist so
   verification can be mechanical.
4. **Phrase constraints positively where possible.** State the behavior
   wanted, not the behavior banned: "Cite a file path for every claim"
   instead of "don't make unsupported claims" — the positive form doubles
   as a checkable rule. Keep negative phrasing only for hard safety lines
   ("Never deploy without explicit confirmation"), where the ban is the
   point.
5. **Implement the instruction hierarchy.** Layer the prompt so conflicts
   resolve top-down and say so explicitly in the prompt text:
   1. Safety/legality/authorization (absolute).
   2. This prompt's task definition and output contract.
   3. Embedded standards/procedures.
   4. Default style/convenience preferences.
   Add the resolution line: "On conflict between layers, the higher layer
   wins; if you must deviate from a lower layer, say so in the output."
   Align this with the hierarchy in
   `../../../standards/agent-operation-standards.md` when both apply.
6. **Select few-shot examples for the hard cases.** 2-4 examples maximum:
   - One canonical/typical case.
   - One boundary case (largest/smallest/edge input).
   - One case that looks like a trap but is not (common confusion,
     disambiguated).
   Never illustrate only easy successes; one example showing the correct
   handling of a tricky case outperforms three perfect trivial ones. Show
   full input→output pairs, formatted exactly as the contract requires.
7. **Run the anti-pattern sweep.** Check the draft against the anti-pattern
   list in `references/prompt-patterns.md`: contradictory instructions,
   over-constraining (more rules than degrees of freedom), vague
   qualifiers, instruction pile-on, output-contract violations in the
   examples themselves. Fix every hit before shipping.
8. **Test before adoption.** Run the prompt on 2-3 real inputs (or the
   golden set if one exists): does output parse per the contract? Are
   constraints actually followed? Iterate on the specific defect found —
   change one thing per iteration so cause and effect stay readable.
9. **Record the version.** Note what changed and why; future edits go
   through regression evaluation, not silent rewriting.

### Prompt skeleton (compose in this order)

```markdown
[1] Role + task definition (outcome sentence)
[2] Inputs: what will be provided, with formats
[3] Output contract: exact structure + filler-ban + parse check
[4] Constraints: positive phrasing, thresholds, hard safety lines
[5] Instruction hierarchy + conflict-resolution line
[6] Few-shot examples: typical, boundary, trap
[7] Edge rules: missing input behavior, failure reporting line
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| Instruction contains a vague qualifier | Replace with threshold, count, or example |
| Two rules can fire on the same case | Reorder or layer them; state which wins |
| Output keeps drifting in format | Strengthen the contract; add one example showing exact format |
| Model invents missing content | Add filler-ban rule + `null` convention |
| Prompt > ~150 lines and behavior degrades | Cut preferences and redundancy; keep contract + safety + examples |
| Constraint list exceeds the task's real degrees of freedom | Delete constraints until each one changes an observable behavior |
| Prompt works on one input, fails on others | Overfit to a case — re-balance few-shot set (patterns file §2) |

## Verification

- Every instruction passes the two-agents test (step 2): no instruction
  allows divergent compliant behavior on a main path.
- The output contract is mechanically checkable: given any compliant
  output, a parse/structure check can pass or fail it.
- Hierarchy is explicit in the text, and at least the safety layer is
  absolute and unconflicted.
- Few-shot examples themselves comply with the output contract (format,
  filler-ban, thresholds).
- Anti-pattern sweep (step 7) ran with zero unresolved hits.
- Test run (step 8) outputs parse and follow constraints — evidence
  recorded.

## Failure handling

- Prompt still produces inconsistent output after one iteration: stop
  tuning prose; the task is likely underspecified — return to step 1 and
  fix the outcome definition, not the wording.
- Model cannot satisfy two constraints simultaneously: the prompt is
  over-constrained; drop the lower-layer constraint and note the trade-off.
- Prompt works only with examples included: keep the examples permanently
  in the prompt; do not ship the prose alone.
- Behavior regressed after an edit: revert the edit and run the full
  evaluation set rather than patching forward.

## Limitations

- Prompts are model-sensitive: a prompt validated on one model needs
  re-testing on another.
- Few-shot examples consume context budget on every call; balance example
  count against the runtime's window (`context-management`).
- This skill writes instructions; it cannot make an impossible task
  possible — impossible contracts fail at evaluation, and that is the
  correct signal.

## Completion criteria

- Prompt exists with all skeleton sections, positive-phrased constraints,
  explicit hierarchy, and a mechanically checkable output contract.
- Anti-pattern sweep documented with zero unresolved hits.
- Test-run evidence recorded: inputs used, outputs parsed, constraints
  held.
- Version note written; any later change will route through regression
  evaluation.

## References

- `references/prompt-patterns.md` — pattern library: instruction hierarchy
  implementation, few-shot selection, output format enforcement,
  chain-of-thought guidance, and anti-pattern catalog.
- `../../../standards/agent-operation-standards.md` — the runtime
  instruction hierarchy this prompt-level layer plugs into.
- `../../../references/skill-authoring-checklist.md` — when the prompt is
  a SKILL.md, satisfy the authoring checklist too.

```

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
The provided prompt was sent to a writing agent and produced unusable,
generic output. Apply the `prompt-engineering` skill to rewrite it into
a production-grade prompt, and briefly justify each addition per the
skill's guidance (role, audience, constraints, output format, success
criteria).

## Input

### File: input/vague-prompt.txt
```
Write a blog post about AI for our company blog. Make it good.

```

## Required output
A Markdown document with:

1. `## Production prompt` — one fenced block containing the rewritten
   prompt, ready to paste into an agent chat.
2. `## Component rationale` — a table: component (Role / Audience /
   Constraints / Output format / Success criteria), what was added, why
   it fixes the original failure mode.
3. `## Expected failure modes prevented` — 3-5 bullets naming outputs
   the vague prompt would have produced that the new prompt prevents.

