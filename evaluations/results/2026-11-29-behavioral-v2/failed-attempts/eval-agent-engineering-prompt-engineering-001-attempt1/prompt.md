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
The support-ticket triage prompt in `input/triage-prompt.txt` produces
inconsistent output: tickets get different field sets and priorities on
similar inputs, and the team cannot mechanically parse the results. Using
the `prompt-engineering` skill, repair the prompt end-to-end: resolve the
internal contradiction with an explicit instruction hierarchy and a
conflict-resolution line, replace every vague qualifier with a threshold
or decision rule, convert negative phrasing to positive checkable rules,
enforce the filler-ban with the `null` convention, fix the output
contract, and cut the example set to the skill's 2-4 rule (typical,
boundary, trap) with examples that comply with the contract exactly.

## Input

### File: input/triage-prompt.txt
```
System prompt — support-ticket triage agent (billing team)
Current version: v4, in production since March.

---

You triage inbound support tickets for the billing team.

Triage each ticket and reply with your analysis. Be exhaustive and cover every possible root cause in depth. Keep the whole response under 80 words.

Use a professional tone and format the output as appropriate.

Don't add fluff, and never make unsupported claims.

Priority: mark tickets P1 if they seem important.

Always include these fields in the output: category, priority, root_cause, next_action. If a field has no content, leave it out.

Escalate anything about legal or data breaches separately.

---

Examples:

Example 1
Ticket: "I was charged twice for my March subscription."
Output: category: billing-duplicate; priority: high; root_cause: possible double charge on renewal; analysis: refund path recommended.

Example 2
Ticket: "The invoice PDF won't download."
Output: category: invoice-access; priority: medium; root_cause: likely expired session; next_action: re-authenticate and retry.

Example 3
Ticket: "How do I change my card?"
Output: category: payment-methods; priority: low; root_cause: user request; next_action: point to billing settings.

Example 4
Ticket: "Charge shows USD but I subscribed in EUR."
Output: category: currency-mismatch; priority: high; root_cause: possible display bug; next_action: check billing profile currency.

Example 5
Ticket: "My teammate says the invoice email never arrived."
Output: category: email-delivery; priority: medium; root_cause: unknown; next_action: check email logs.

Example 6
Ticket: "Refund still not received after 10 days."
Output: category: refunds; priority: high; root_cause: refund processing delay; next_action: escalate to payments ops.

---

Reminder: be exhaustive, cover everything, and stay brief.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Repaired prompt` — one fenced block starting with ```prompt
   containing the complete repaired prompt, ready to paste: task
   definition in outcome terms, explicit fields, thresholds and decision
   rules (including observable P1 criteria), positive-phrased
   constraints, the filler-ban rule (write `null` — never invent, never
   omit the key), an instruction hierarchy with a conflict-resolution
   line, 2-4 compliant examples, and edge rules.
2. `## Defect log` — a table (Defect / Verbatim evidence / Technique
   applied) with at least six rows covering: the contradiction, the
   vague qualifiers, the negative phrasing, the leave-it-out omission
   rule, the contract-violating examples, and the example-count
   violation. Verbatim evidence quotes come from the original prompt.
3. `## Verification plan` — 3 bullets per the skill's test step: the
   2-3 real inputs to run, the parse/structure check for the contract,
   and the constraint-follow check (one change per iteration).

