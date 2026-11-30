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
   examples themselves. Include the no-op sweep: delete any instruction
   the model already obeys by default — it pays context cost to say
   nothing [compression lever re-expressed from mattpocock/skills
   writing-for-agents, MIT]. Fix every hit before shipping.
8. **Test before adoption.** Run the prompt on 2-3 real inputs (or the
   golden set if one exists): does output parse per the contract? Are
   constraints actually followed? Iterate on the specific defect found —
   change one thing per iteration so cause and effect stay readable.
9. **Record the version.** Note what changed and why; future edits go
   through regression evaluation, not silent rewriting. When the prompt is
   a SKILL.md description, validate triggering with a should/should-not-
   trigger query set including near-miss negatives before shipping
   [description trigger-optimization method re-expressed from
   anthropics/skills skill-creator, Apache-2.0].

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
