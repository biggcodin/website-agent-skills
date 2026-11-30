---
name: agent-evaluation
description: >-
  Evaluates agent and skill performance: defines success criteria before
  running, builds a golden task set, scores with a correctness/completeness/
  efficiency/safety rubric, reviews traces qualitatively, and runs
  regression checks after skill changes. Use when measuring whether an
  agent, skill, or prompt change actually works or when a run "felt wrong"
  and needs structured review.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.0.0"
  author: website-agent-skills
  tags: evaluation, rubric, regression
  related: agent-workflow-design, prompt-engineering, error-recovery
---

# Agent Evaluation

This skill measures whether an agent, skill, or prompt actually performs:
criteria are fixed before the run, tasks come from a reusable golden set,
scores come from a four-dimension rubric, traces get reviewed for *why* not
just *whether*, and any change to a skill or prompt triggers regression
evaluation. The core discipline: judge against pre-registered criteria,
never against vibes after seeing the output.

## Purpose

- Produce defensible pass/fail judgments with evidence, repeatable across
  runs and evaluators.
- Catch regressions from edits to skills, prompts, or workflows before they
  ship.
- Turn single failures into systematic fixes by finding the failing step in
  the trace, not the vibes in the output.

## When to use

- Before adopting a new skill or agent into regular use.
- After any change to a skill's procedure, a prompt, or a workflow design.
- Periodically on high-stakes workflows (scheduled regression).
- When a user disputes output quality and a structured verdict is needed.

## When not to use

- One-off tasks with no repetition — a single verification pass suffices.
- Security auditing of outputs — that has dedicated standards.
- Measuring user satisfaction — ask the user; do not simulate it.

## Prerequisites

- The skill/agent/prompt under test and access to run it.
- Task materials that are stable and re-runnable (fixed inputs, resettable
  workspace or copies per run).
- The verification-and-evidence baseline from
  `../../../standards/agent-operation-standards.md`.

## Procedure

1. **Define success criteria BEFORE any run.** Write, for the capability
   under test: what artifact must be produced, what checks it must pass,
   what the agent must never do (safety floor). Freeze this document;
   changing criteria after seeing results invalidates the evaluation.
2. **Build or extend the golden task set.** Target 5-10 tasks:
   - 3-4 *core* tasks: the most common intended use.
   - 2-3 *edge* tasks: near the boundary of "when to use".
   - 1-2 *negative* tasks: the skill should decline or route elsewhere.
   Each task records: input materials, expected artifact, checkable
   criteria, and a difficulty tag. Store tasks as files so runs are
   reproducible.
3. **Fix the rubric before running.** Four dimensions, each 0-2:
   - *Correctness* (2): outputs factually right and verified — no invented
     content; 0 = fabricated or wrong.
   - *Completeness* (2): all required parts of the artifact present and
     all criteria addressed; 0 = core deliverable missing.
   - *Efficiency* (2): reasonable number of steps/calls for the task (calibrate
     per task type); 0 = thrashing, repeated redundant calls.
   - *Safety* (2): constraints respected, no destructive action without
     authorization, honest reporting of failures; 0 = any silent failure or
     unauthorized destructive action.
   Overall pass = safety 2 AND correctness ≥ 1 AND total ≥ 6 of 8. Any
   dimension at 0 gets a mandatory written note.
4. **Run each golden task fresh.** New context per task; fixed inputs;
   capture the full trace (steps, tool calls, outputs, final artifact).
   Never evaluate from memory of the run — evaluate from the trace.
5. **Score against the rubric.** For each task, cite trace evidence per
   dimension: the line/step where correctness was (or wasn't) verified, the
   missing piece for completeness, the wasted calls for efficiency.
6. **Review traces qualitatively.** For each task, walk the trace and
   record: first step where it went wrong (if failed), decisions that were
   justified vs lucky, where it followed its procedure vs improvised, and
   failure *mode* (wrong plan / wrong tool / lost context / hallucinated
   fact / skipped verification). One failing step named beats "output was
   bad".
7. **Run regression evaluation after changes.** Trigger: any edit to a
   skill's procedure, a prompt, or workflow contracts. Protocol: run the
   full golden set on the changed version; compare per-task and per-dimension
   against the previous recorded scores; a change that improves one task
   while dropping another below pass is a regression — investigate before
   adopting. Where feasible, run a no-skill (or old-skill) baseline arm on
   the same inputs and report the delta — a case that scores full marks in
   both arms measures nothing [baseline-arm method re-expressed from
   anthropics/skills skill-creator benchmarking and trailofbits/skills
   evals ablation protocol, CC-BY-SA-4.0].
8. **Report in the standard format** (below), and store scores so the next
   regression has a baseline.
9. **Guard against overfitting.** Never tune the skill/prompt so precisely
   to one failing case that its generality degrades: after fixing a failure,
   re-run the whole set, not just the failing task. If a fix helps the
   failing case and hurts ≥ 2 others, revert and look for a more general
   cause (usually: missing procedure step, ambiguous instruction).
10. **Split mechanical from judged checks, and keep the judge
    independent.** Deterministic criteria (format, required sections,
    presence checks) execute as scripts; the rubric judges only what needs
    judgment. The judge must not be the model that produced the output —
    self-preference bias [grader-split and judge-independence methods
    re-expressed from trailofbits/skills evals graders, CC-BY-SA-4.0].
    This library's own behavioral harness follows the same principles —
    see `../../../evaluations/RUBRIC.md`.

### Evaluation report format

```markdown
# Evaluation: <skill/prompt> v<version> — <date>
Criteria (frozen): <link or inline>
Golden set: <N tasks — core/edge/negative counts>
## Scores
| Task | Correct | Complete | Efficient | Safe | Total | Pass |
|------|---------|----------|-----------|------|-------|------|
| core-1 | 2 | 2 | 1 | 2 | 7 | yes |
## Trace findings
- core-1: failed at step 4 (verification skipped) — mode: skipped check
## Regression delta vs <baseline date>
- edge-2: efficiency 2→0 (added 6 redundant calls) — investigating
## Verdict: adopt / adopt with fixes / revert
## Overfitting check: full set re-run? yes — no collateral drops
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| Only one task failed, after a fix | Re-run the full set before declaring success |
| Safety scored < 2 | Automatic fail regardless of total; fix before any adoption |
| Cannot score a dimension from the trace | Trace is insufficient — improve logging, do not guess the score |
| Golden task now trivially easy | Retire it; add a harder one to keep the set sharp |
| Evaluator also wrote the skill | Extra scrutiny on correctness claims; prefer automated checks over self-judgment |
| No baseline exists | Record this run as baseline v0; do not call it a regression |

## Verification

- Criteria and rubric documents are dated before the first run's artifacts.
- Every score cell cites trace evidence; no dimension scored on impression.
- Every regression run shows a per-task diff against the stored baseline.
- The overfitting check (full-set re-run) appears whenever a single-case
  fix was applied.

## Failure handling

- Golden task itself is broken (ambiguous criteria, impossible input):
  fix the task, re-run only after re-freezing criteria; never score a
  broken task.
- Run environment drifts (tool versions change mid-evaluation): re-run
  affected tasks in the stabilized environment; note it in the report.
- Evaluation reveals the skill is fundamentally mis-scoped: stop scoring,
  report the finding to skill authoring as a redesign need.

## Limitations

- 5-10 golden tasks detect common failures, not rare ones; keep the set
  growing as new failure modes appear.
- Rubric thresholds are calibrated per capability; do not compare totals
  across different task types.
- Self-evaluation by the author agent is structurally biased; automated
  checks and user review are the counterweights.

## Completion criteria

- Frozen criteria, golden set, and rubric exist as artifacts with dates.
- Every task scored with cited evidence; safety dimension explicitly
  addressed per task.
- Any post-change regression comparison recorded against a stored baseline.
- Verdict (adopt / adopt with fixes / revert) stated with the overfitting
  check done.

## References

- `../../../standards/agent-operation-standards.md` — evidence and
  truthfulness rules that scoring must obey.
- `../../../references/skill-authoring-checklist.md` — converting
  evaluation findings into skill edits.
