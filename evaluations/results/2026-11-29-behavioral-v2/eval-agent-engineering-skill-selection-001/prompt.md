# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/skill-selection
```markdown
---
name: skill-selection
description: >-
  Discovers and activates the right skills for a task: reads the skill
  catalog, matches task requirements against skill descriptions, resolves
  ambiguity between similar skills with a specificity rule, combines a
  primary skill with auxiliary ones, and rejects irrelevant candidates. Use
  when starting a task, when multiple skills could apply, or when a chosen
  skill seems to be underperforming.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: discovery, routing, activation
  related: context-management, task-planning, agent-evaluation
---

# Skill Selection

This skill is the router: given a task, it finds candidate skills in the
catalog, matches them against what the task actually requires, resolves
look-alike conflicts, composes a primary skill with auxiliary ones, and
re-checks the choice mid-task if evidence suggests a mis-selection. Output
of this skill is an explicit activation decision, recorded, with reasons —
never a silent default.

## Purpose

- Route each task to the most specific applicable skill, so procedures are
  followed rather than improvised.
- Prevent two failure modes: activating nothing (improvisation) and
  activating everything (context waste and conflicting instructions).
- Make skill choices auditable: which skills were considered, which were
  chosen, and why.

## When to use

- Starting any non-trivial task, before execution begins.
- More than one skill's description plausibly matches the task.
- The user names a skill explicitly — verify it fits before activating.
- Mid-task, when the active skill's procedure no longer matches reality.

## When not to use

- The task matches exactly one obvious skill with no competition — activate
  it directly and proceed.
- Inside an already-activated skill's procedure — finish it before
  routing again (mid-task re-routing is only for genuine mis-fit).
- Creating or editing skill files themselves — that is authoring work, use
  the authoring checklist instead.

## Prerequisites

- Access to the skill catalog: the `skills/` directory listing and each
  candidate's frontmatter (name, description, metadata).
- The task statement with its constraints and expected artifacts.
- The routing convention in `../../../references/agent-skills-spec-summary.md`
  (descriptions drive activation; bodies load on demand).

## Procedure

1. **Extract task requirements.** From the task statement list: domain
   (what kind of work), artifacts (what must exist afterward), actions
   (verbs: audit, build, fix, review, plan), constraints. This is the
   matching target — do this before opening the catalog.
2. **Scan the catalog.** Read domain directory names and skill
   descriptions only (frontmatter), not full bodies. Build a candidate
   list of every skill whose description names the task's domain, artifacts,
   or trigger phrases. Expect 1-5 candidates; more means your extraction
   (step 1) was too vague.
3. **Match candidates against requirements.** For each candidate score:
   - *Domain match*: does it operate on the same kind of object?
   - *Action match*: does its procedure produce what the task needs?
   - *Scope match*: is the task inside its "When to use" and outside its
     "When not to use"?
   Discard any candidate failing two or more of the three.
4. **Resolve ambiguity with the specificity rule.** When two candidates
   both match: pick the one whose scope is narrower and more precisely
   about this task. The general skill loses to the specific one. If a
   specific skill exists for the exact artifact type (e.g. a PDF skill vs
   a generic documentation skill for a PDF deliverable), the specific one
   wins. If still tied, decide by the task's dominant verb: what the user
   asked to *do* maps to the skill whose procedure does that thing.
5. **Compose primary + auxiliary.** Exactly one skill is primary (its
   procedure governs execution order and its verification defines done).
   Others may be auxiliary (loaded for one section, e.g. `context-management`
   for handoff format, `error-recovery` for failure handling). Record:
   "primary: X; auxiliary: Y (for <purpose>), Z (for <purpose>)". Never let
   an auxiliary skill's procedure override the primary's ordering; on
   conflict, surface it to the user with a recommendation.
6. **Reject irrelevant candidates explicitly.** For the runner-ups, write
   one line each: "not <skill>: <reason>". This prevents re-litigating the
   same choice later and catches wrong rejections early.
7. **Load the primary skill's full body and execute.** Load auxiliary
   bodies lazily — only when the primary's procedure reaches the section
   that needs them.
8. **Re-evaluate fit after partial execution.** After the first 2-3
   procedure steps, check: is the skill producing the artifacts the task
   needs? Mis-fit signals (see below) trigger re-routing via steps 1-6 on
   the remainder, noting the switch in the task record.

### Mis-fit signals (trigger re-evaluation)

- The procedure's steps cannot map onto the actual task materials.
- The skill's verification steps would pass without producing the
  user's requested artifact.
- The skill keeps bouncing you into "when not to use" territory.
- Progress stalls twice at the same step for reasons the skill does not
  address.

### Ambiguity resolution examples

| Task | Competing skills | Winner | Rule applied |
|------|-----------------|--------|--------------|
| "fix failing CI on the auth module" | general code review vs testing-focused fix skill | testing-focused | specificity: narrower scope |
| "make the landing page faster" | performance skill vs frontend skill | performance | dominant verb: *optimize* |
| "write release notes from this diff" | documentation skill vs prompt-engineering skill | documentation | domain + artifact match |
| "plan and then build the report" | task-planning vs the build skill | task-planning first, then build | composition, not competition |

## Decision guidance

| Situation | Action |
|-----------|--------|
| Zero candidates match | Say so; propose executing with general procedure and note no skill governed the work |
| User names a skill that mis-fits | Surface the mis-fit with reasons; follow the user if they confirm |
| Two skills tie on specificity | Break by dominant verb of the request |
| Auxiliary skill conflicts with primary | Primary's procedure wins for ordering; report the conflict |
| Task changes scope mid-execution | Re-run steps 1-6 on the delta; keep completed work if still valid |
| Skill fits but is failing | Check `error-recovery` before concluding the skill itself was wrong |

## Verification

- The activation decision is recorded: primary, auxiliaries, runner-up
  rejections with one-line reasons.
- The primary skill's "When not to use" list was checked against the task
  and none of its items apply.
- First 2-3 procedure steps of the primary skill mapped successfully onto
  real task materials (re-evaluation gate passed).
- Only activated skill bodies were loaded; the catalog was scanned at
  description level, not fully ingested.

## Failure handling

- No skill fits: proceed with the operation standards' baseline lifecycle,
  state plainly that no skill governed this work, and flag the gap as a
  candidate for a new skill.
- Wrong skill discovered mid-task: stop, preserve partial results, re-route
  the remainder, and record the switch and its reason.
- Two primaries contending (user request vs task structure): follow the
  user's direct instruction, note the deviation.

## Limitations

- Selection quality is bounded by catalog description quality; vague
  descriptions produce vague routing.
- Does not evaluate how well a skill performed overall — after-the-fact
  assessment belongs to `agent-evaluation`.
- Specificity is judged from descriptions and scope sections, not from
  running the skills.

## Completion criteria

- A routing record exists: requirements, candidates, winner, auxiliaries,
  rejections.
- The primary skill ran to its own completion criteria (or a documented
  re-route replaced it).
- No auxiliary skill's procedure overrode the primary's ordering.
- Any no-skill-fit case is reported, not hidden.

## References

- `../../../references/agent-skills-spec-summary.md` — catalog and
  activation conventions this router implements.
- `../../../standards/agent-operation-standards.md` — lifecycle step 1
  (orient: identify required skills) that this skill executes.
- `../../../references/skill-authoring-checklist.md` — when routing
  failures reveal a description needs improvement.

```

## Task
The engineering lead's request in `input/request.md` must be routed
before Friday. Using the `skill-selection` skill and the catalog excerpt
in `input/catalog-excerpt.md`, produce the routing record: extract the
task requirements first, match candidates on domain/action/scope, resolve
the prompt-engineering vs agent-evaluation look-alike with the
specificity rule and the dominant verb, compose exactly one primary with
auxiliaries-for-a-purpose, write explicit one-line rejections for every
runner-up, check the primary's "when not to use" list, handle the
stakeholder's named-skill demand correctly, and state the first 2-3
steps of the primary skill mapped onto this task's actual materials as
the re-evaluation gate.

## Input

### File: input/catalog-excerpt.md
```
# Skill catalog excerpt — agent platform library (description-level)

Routing input for new tasks. Below: each candidate's name, its catalog
description, and the first line of its "When not to use" section.

---

name: agent-evaluation
description: Evaluates agent and skill performance — defines success criteria before running, builds a golden task set, scores with a correctness/completeness/efficiency/safety rubric, reviews traces qualitatively, and runs regression checks after skill changes. Use when measuring whether an agent, skill, or prompt change actually works or when a run "felt wrong" and needs structured review.
when-not-to-use first line: One-off tasks with no repetition.

name: prompt-engineering
description: Designs instructions for agents and LLMs — specificity techniques, output format contracts, constraint phrasing, instruction hierarchies, few-shot selection, anti-pattern checks. Use when writing or repairing system prompts, agent briefs, or skill procedures that produce inconsistent output.
when-not-to-use first line: Evaluating whether a prompt works — build the golden set and run agent-evaluation instead.

name: error-recovery
description: Recovers from agent task failures — classifies the failure type from a taxonomy, applies bounded retry-with-adjustment, preserves partial results, escalates to the human at defined criteria. Use when a step failed twice or a task is stuck.
when-not-to-use first line: First failure of a tool call — retry once with adjusted parameters first.

name: agent-workflow-design
description: Designs multi-phase agent workflows — phase decomposition, artifact contracts, decision gates, fan-out/fan-in parallel workers, aggregation with deduplication, human checkpoints. Use when a task needs multiple coordinated agents or phases.
when-not-to-use first line: Single-agent tasks that fit one skill.

name: task-planning
description: Decomposes complex engineering tasks into ordered, verifiable subtasks with dependencies, success criteria, and parallelization. Use when a task spans multiple steps or skills.
when-not-to-use first line: Single-step, single-file edits.

name: context-management
description: Manages the agent's context window as a budget — progressive loading, checkpoint summaries, state handoff between phases, durable facts to files. Use when tasks are long or context feels crowded.
when-not-to-use first line: Short tasks that fit comfortably in context.

name: testing/debugging-methodology
description: Systematically root-causes failures in software systems — reproduce, isolate, bisect, fix, verify. Use when application code misbehaves and the cause is unknown.
when-not-to-use first line: Failures of agent behavior rather than code.

name: code-quality/code-review
description: Reviews code changes for defects, style, and maintainability before merge. Use when a diff needs review.
when-not-to-use first line: Non-code artifacts (prompts, plans, docs).

```

### File: input/request.md
```
# Internal request — invoice-classifier agent, pre-ship check

From: Marcus T., engineering lead
To: agent platform team
Deadline: ship freeze is Friday.

Background: our invoice-classifier agent reads supplier invoices and assigns approval queues. Last Tuesday we tweaked its system prompt ("be stricter about P.O. numbers"). Since then, support says outputs got worse — wrong queues, some invoices routed to nobody. But when we eyeball 5 samples it looks fine, so we are not sure the tweak did anything at all.

What we need before Friday: a straight answer on whether the prompt tweak actually made it worse, and if so, exactly which behaviors broke — then a fix we can trust.

Priya's take (please just do this): "just have prompt-engineering fix the prompt again — that's what it's for. Nobody has time for a whole evaluation project."

Attachments: the agent's run history (last 40 runs: 20 before the tweak, 20 after), the current and previous prompt versions, and the raw output logs for all 40 runs (each run has a full trace with tool calls and final artifact).

Constraints we are operating under:
- Ship freeze is Friday 17:00; after that the next window is in three weeks.
- The classifier's code, model, and tool integrations are frozen — we will not touch them.
- Support triage rota changes Monday, so whoever is on call inherits whatever prompt state we leave behind.
- Budget: we can afford one focused workstream this week, not two parallel ones.

Note: we do NOT want to change the classifier's code — the model and tools are fine; this is purely about whether the prompt edit regressed routing behavior and how to recover from it safely.

What a good outcome looks like to us: either (a) evidence that the tweak is harmless and we ship, or (b) evidence it regressed specific routing behaviors plus a repaired prompt we can trust, re-checked the same way. What we do not want is another blind prompt rewrite on top of an unmeasured one.


```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Task requirements` — domain, artifacts, actions (verbs), and
   constraints extracted from the request before any catalog matching.
2. `## Candidate matching` — a table (Candidate / Domain match / Action
   match / Scope match / Verdict) scoring every plausible catalog
   candidate on the three criteria and discarding those failing two or
   more.
3. `## Routing decision` — the recorded decision in the skill's format:
   `Primary: agent-evaluation` and `Auxiliary: prompt-engineering (for
   <purpose — the post-evidence prompt fix>, loaded lazily)`; the
   primary's "when not to use" items checked against this task; and a
   note that no auxiliary overrides the primary's ordering.
4. `## Rejections` — one line per runner-up in the form `not <skill>:
   <reason>`, covering at minimum prompt-engineering-as-primary,
   testing/debugging-methodology, code-quality/code-review, and
   error-recovery, each refuted specifically.
5. `## Stakeholder conflict` — Priya's named skill surfaced as a
   mis-fit with reasons (prompt-engineering writes prompts; it cannot
   measure whether a change regressed; its own "when not to use" says
   evaluation belongs to agent-evaluation), and what happens if she
   confirms anyway (follow the user, note the deviation in the record).
6. `## Re-evaluation gate` — the first 2-3 steps of agent-evaluation
   mapped onto the real materials: freeze criteria now, assemble the
   golden set from the 40 runs with core/edge/negative coverage, and
   score from the saved traces; state what each step produces here.

