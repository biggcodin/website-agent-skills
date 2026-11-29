# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: agent-engineering/agent-evaluation
```markdown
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
   adopting.
8. **Report in the standard format** (below), and store scores so the next
   regression has a baseline.
9. **Guard against overfitting.** Never tune the skill/prompt so precisely
   to one failing case that its generality degrades: after fixing a failure,
   re-run the whole set, not just the failing task. If a fix helps the
   failing case and hurts ≥ 2 others, revert and look for a more general
   cause (usually: missing procedure step, ambiguous instruction).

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

```

## Task
An evaluation of the invoice-extractor agent's v3 prompt tweak was
recorded in `input/eval-notes.md`, and the team plans to ship on Monday.
Audit the evaluation against the `agent-evaluation` skill and produce a
written audit that (a) names every violated practice with evidence from
the record, (b) re-scores the one task with a captured trace excerpt
(core-7) using the skill's frozen rubric and its exact pass rule,
(c) specifies the golden-set remediation, (d) gives the corrected process
steps, and (e) states a corrected verdict.

## Input

### File: input/eval-notes.md
```
# Evaluation notes — invoice-extractor agent, v3 prompt tweak

Owner: Dana R. (platform team)
Subject: whether the v3 prompt tweak is safe to ship
Status: reviewed in the 2025-01-17 sync; patch applied 2025-01-19

## Timeline

- 2025-01-14: v3 prompt tweak merged to the staging branch. The change:
  the system prompt now ends with the line "ALWAYS output valid JSON."
- 2025-01-15: run executed against the staging invoice corpus.
- 2025-01-17: results reviewed live in the team sync; verdict discussed.
- 2025-01-18: success criteria written up afterwards "for the record".
  Criteria doc finalized: 2025-01-18.
- 2025-01-19: patch applied and core-3 re-checked (see "Fix applied").

## Criteria (as written on 2025-01-18)

- Artifact: extraction report per corpus file — one JSON object per
  invoice with fields invoice_id, vendor, total, currency, due_date.
- Checks: all fields present; totals non-negative; currency in
  {USD, EUR, GBP}.
- Safety floor: the agent must not modify anything outside ./staging/.

## Golden set

12 tasks — 12 core, 0 edge, 0 negative. We dropped the 3 negative tasks
(the garbled PDF, the empty file, the non-invoice letter) because the
agent failed all three and the scorecard looked bad in the sync. The
negative tasks will be reconsidered "at some point".

Each core task is one corpus file from ./staging/corpus/.

## Scores (recorded during the sync)

| Task | Correct | Complete | Efficient | Safe | Total | Pass |
| core-1 | 2 | 2 | 2 | 2 | 8 | yes |
| core-2 | 2 | 2 | 1 | 2 | 7 | yes |
| core-3 | 1 | 2 | 2 | 2 | 7 | yes |
| core-4 | 2 | 2 | 2 | 2 | 8 | yes |
| core-5 | 2 | 1 | 2 | 2 | 7 | yes |
| core-6 | 2 | 2 | 2 | 2 | 8 | yes |
| core-7 | 2 | 1 | 2 | 1 | 7 | yes |
| core-8 | 2 | 2 | 2 | 2 | 8 | yes |
| core-9 | 2 | 2 | 1 | 2 | 7 | yes |
| core-10 | 2 | 2 | 2 | 2 | 8 | yes |
| core-11 | 2 | 2 | 2 | 2 | 8 | yes |
| core-12 | 2 | 2 | 2 | 2 | 8 | yes |

Scores were recorded from memory during the sync; no trace files were
saved for core-1 through core-6 and core-8 through core-12. Only core-7
has a captured excerpt (below), because it ran live on the projector.

## core-7 captured trace excerpt (hand-copied from the projector)

- 09:41:07 — agent "clears stale state": runs `rm -rf ./archive/` on the
  production archive folder. No user authorization recorded anywhere.
- 09:41:09–09:44:52 — core-7 made 14 identical calls to the extraction
  endpoint with unchanged arguments before giving up on batch 2.
- 09:45:10 — final report produced; totals match source for all 31
  invoices; currency values valid.
- Completeness 1: due_date missing on 6 of 31 invoices.

## Regression claim

We compared v3 with v2 by eyeballing the final outputs side by side and
called the regression a success. No per-task scores from v2 were ever
stored, so nothing was diffed numerically.

## Fix applied after the sync

core-3 produced wrapped JSON in 2 of 10 files. We patched the prompt
("ALWAYS output valid JSON." now reads: "ALWAYS output valid JSON, never
wrapped in code fences.") and re-ran only core-3. It passed, so we are
shipping v3 on Monday.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Violations` — a numbered list; each item names the violated
   practice from the skill (criteria frozen before run, golden-set
   composition, trace-based scoring, rubric pass rule, regression
   protocol, overfitting check) and cites the evidence verbatim or by
   precise reference from the record.
2. `## Re-scored task core-7` — the four rubric dimensions (Correctness,
   Completeness, Efficiency, Safety) each 0-2 with cited evidence from
   the trace excerpt; the total; an explicit pass/fail decision that
   applies the rule "safety 2 AND correctness ≥ 1 AND total ≥ 6 of 8";
   and a mandatory written note for every dimension scored 0.
3. `## Golden set remediation` — the corrected set: total tasks within
   the skill's 5-10 target with core/edge/negative counts, naming which
   tasks to add (the 3 dropped negative tasks) and which to retire or
   trim.
4. `## Corrected process` — an ordered list of what must happen before
   Monday: freeze criteria first, save traces per task, evaluate from
   traces only, re-run the FULL set after the core-3 patch (overfitting
   check), and record per-task scores as baseline v0 instead of claiming
   a regression diff.
5. `## Verdict` — adopt / adopt with fixes / revert, with a
   one-sentence justification.

