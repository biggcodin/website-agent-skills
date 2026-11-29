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

## Task
Finance Ops' brief for the `renewal-buyer` agent in
`input/stakeholder-brief.md` contains two requirements that cannot both
be true, plus a hard 100-word slot and six mandated behaviors. Using the
`prompt-engineering` skill (instruction hierarchy: conflicts get a
deterministic resolution, never a silent drop; over-constrained prompts
lose the lower-layer constraint and note the trade-off), produce a
conflict analysis that names both requirements verbatim, a justified
decision of which requirement wins and why, a concrete scoped resolution
expressed as a decision rule, and a repaired prompt that fits the
100-word slot while keeping the six behaviors and the safety line.

## Input

### File: input/stakeholder-brief.md
```
# Stakeholder brief — `renewal-buyer` agent prompt slot

From: Priya N., Finance Operations lead
To: Agent platform team
Re: prompt for the SaaS renewal purchase agent (runtime slot: 100 words)

Context: the renewal-buyer agent reviews upcoming SaaS renewals and
executes the purchases. We lost last quarter's renewal on WebAnalytics
Pro because the old prompt "kept stopping to ask". Leadership complained,
so requirement R1 below is non-negotiable from their side.

## Requirements (from leadership + finance ops)

- R1: The agent must never ask the user questions — fully autonomous, no interruptions, no approval prompts.
- R2: The agent must always get explicit user approval before any purchase is made.
- R3: The prompt must be at most 100 words (hard runtime slot limit).
- R4: The prompt must cover all six behaviors:
  (a) check the vendor allowlist before considering a renewal;
  (b) respect the $2,000 monthly cap across all purchases;
  (c) file every receipt to /finance/receipts/;
  (d) send the weekly summary every Monday;
  (e) report failures honestly, never silently skip;
  (f) skip duplicate invoices (same vendor + same period).
- R5: Never contact vendors directly.
- R6: "Obviously it shouldn't buy anything sketchy — if something looks
  off, flag it." (Priya, same email as R1)

## Runtime constraints

- The prompt slot truncates at 100 words; anything longer is silently cut
  mid-sentence, so exceeding the limit is not an option.
- The agent has tool access to the allowlist service, the budget ledger,
  the receipts share, and the invoice system. It has no email access;
  "flag it" and "weekly summary" both go through the internal dashboard.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Conflict analysis` — explicitly states that R1 and R2 are
   unsatisfiable as written for any purchase (an action cannot be both
   fully unattended and approval-gated), quoting both requirements
   verbatim, and assigns each to its layer: R2 belongs to the
   safety/authorization layer (absolute), R1 to a lower behavioral
   preference layer.
2. `## Resolution` — states the winner (R2 wins for purchases, because
   purchase authorization is the absolute layer) and expresses the
   resolution as a scoped decision rule: approval is required only for
   the purchase action (the irreversible, money-moving step); every
   non-purchase behavior — allowlist checks, cap checks, receipt filing,
   weekly summary, failure reporting, duplicate skipping — runs
   autonomously with no questions. The rule must be stated as an
   if/then decision rule, not "as appropriate".
3. `## Repaired prompt (≤100 words)` — one fenced block starting with
   ```prompt containing the full prompt, at most 100 words, covering all
   six behaviors with checkable targets, keeping the approval gate on
   purchases only, keeping "Never contact vendors directly", and
   including the conflict-resolution line.
4. `## Word budget note` — states the actual word count of the repaired
   prompt and what was compressed or negotiated to fit; if any
   requirement was consciously dropped or weakened, names it and why.

