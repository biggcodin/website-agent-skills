# Prompt Patterns

Pattern library for `prompt-engineering`. Each pattern states the problem,
the pattern, and a minimal original example. Use these when the main
SKILL.md procedure flags a defect; do not paste them wholesale into prompts.

## 1. Instruction hierarchy implementation

### Problem
Agents receive instructions from several sources (system prompt, task
brief, embedded standards, user mid-task). Without a declared order, the
model resolves conflicts unpredictably, usually by recency.

### Pattern: declared precedence ladder
Write the ladder explicitly inside the prompt, then make every rule
declare its level. Keep ladders to 4-5 levels; deeper ladders are never
consulted.

```markdown
Precedence (highest wins):
1. Safety, legality, authorization — never overridden.
2. Task contract: outcome sentence + output format below.
3. Procedure and standards quoted below.
4. Style preferences — drop these before breaking level 2.

On conflict: obey the higher level and add a line to the output:
"Deviation: <lower rule> not followed because <reason>."
```

### Pattern: level-tagging rules
Tag each rule with its level so the model can reason about conflicts:

```markdown
[L1] Never overwrite files outside /build/.
[L2] Output must be a JSON object with keys: summary, findings, files.
[L3] Prefer one paragraph per finding.
```

When a new rule arrives mid-task, the agent can slot it: "user says
JSON keys must be renamed" is L2-from-the-user — replace the L2 rule
explicitly rather than silently stacking.

### Pattern: conflict surfacing over silent resolution
Ban silent downward resolution. The deviation line is auditable and lets
the caller fix the ladder instead of wondering why behavior shifted.

## 2. Few-shot selection

### Problem
Examples dominate behavior: models copy surface features of examples,
including format drift and shortcuts. Easy-only examples teach the model
that everything is easy.

### Pattern: hard-case triad
Select 2-4 examples, always including:
1. **Typical** — the most common input shape.
2. **Boundary** — extreme size, empty input, unusual but valid case.
3. **Trap** — looks like case A but is case B; demonstrates the
   disambiguation rule.

```markdown
Example 3 (trap — see the difference):
Input: "update the docs to match v2"     ← v2 is a flag, not a version bump
Correct output: asks/edits flag docs only
Example 3-wrong (never output): rewriting all version strings
```

### Pattern: paired counter-example
For rules the model tends to violate, show the wrong output explicitly
labeled, right next to the correct one. Contrast teaches faster than
repetition:

```markdown
WRONG: {"summary": "done", "findings": []}          ← filler summary
RIGHT: {"summary": "2 findings on 3 files", "findings": [...]}
```

### Pattern: example-input fidelity
Examples must match the real pipeline: same formatting, same edge
behavior, same `null` conventions as the output contract. An example
that violates the contract is worse than no example — the model learns
the violation.

### Selection checklist
- [ ] Every example's output would pass the output contract checker.
- [ ] At least one example exercises the filler-ban rule.
- [ ] The trap example's distinguishing cue is visible in the input, not
      explained only in prose.
- [ ] No two examples contradict each other on any rule.

## 3. Output format enforcement patterns

### Problem
Instructions like "return JSON" produce JSON *most of the time*. Formats
need enforcement mechanisms, not just requests.

### Pattern: contract with parse check
Define the structure, then state the check the receiver will run:

```markdown
Output: JSON object, keys in this order: id, verdict, evidence.
"verdict" ∈ {pass, fail, blocked}; "evidence" is an array of file:line
strings. This output is parsed by: jq -e '.verdict'; malformed output is
rejected and the step reruns.
```

Naming the receiver's check converts the format from preference to
requirement.

### Pattern: filler ban + null convention
Invented content is the main failure of structured output. Pair every
contract with:

```markdown
If a field has no content, set it to null. Never omit keys. Never
invent plausible-looking values to fill gaps.
```

### Pattern: template-first output
For long artifacts, give the skeleton with slots instead of describing
prose:

```markdown
# Audit: {target}
## Findings
- {id}: {severity} — {one-line statement} ({file:line})
## Verified checks
- {check}: {pass|fail} — {evidence}
```

Slots constrain length and structure simultaneously.

### Pattern: trailing anchor
Long prompts cause instruction fade; instructions at the top get followed
less by the end. Repeat the contract in one line at the very end:

```markdown
Remember: output ONLY the JSON object defined above — no preamble.
```

## 4. Chain-of-thought guidance

### Problem
Unstructured "think step by step" invitations produce visible filler and
can leak reasoning into deliverables. Reasoning guidance should serve the
task's actual decisions.

### Pattern: structured reasoning slots
Ask for reasoning in named, short slots tied to decisions, not free-form
monologue:

```markdown
Before the verdict, include a "reasoning" object with exactly:
- "checked": list of checks performed (each ≤ 12 words)
- "decisive": the single fact that determined the verdict
```

### Pattern: plan-then-act for multi-step tasks
For tasks with ordering hazards, request a plan artifact first, then
execution against it — this is prompt-level support for task-planning:

```markdown
Step 1 — output a numbered plan (≤ 8 items, each with a check).
Step 2 — execute items in order; if reality diverges, revise the plan
in place and note the revision number.
```

### Pattern: verify-before-final
Make self-verification an explicit output section rather than a virtue
appeal:

```markdown
End with "self_check": for each contract key, state how you verified it.
If any check failed, set verdict to "blocked" instead of guessing.
```

### Anti-pattern: reasoning leakage
If downstream consumers parse the output, visible reasoning breaks the
parse. Either slot it (above) or route it to a separate field the parser
ignores. Never mix "show your work" with "return only JSON" without
resolving where the work goes.

## 5. Prompt anti-patterns

| # | Anti-pattern | Symptom | Fix |
|---|--------------|---------|-----|
| 1 | Vague qualifiers ("good", "appropriate", "robust") | Output quality varies run to run | Replace with threshold, count, or example |
| 2 | Contradictory instructions ("be exhaustive" + "keep it short") | Random which one wins | Layer them: exhaustive for X section, short for Y |
| 3 | Over-constraining (rules ≥ degrees of freedom) | Degenerate or evasive output; rules ignored wholesale | Delete rules until each changes an observable behavior |
| 4 | Instruction pile-on (20 micro-rules, no hierarchy) | Model follows the most recent ones only | Group into the precedence ladder |
| 5 | Negative-only phrasing ("don't be vague") | Model avoids one failure, invents another | State the wanted behavior; keep negatives for safety lines only |
| 6 | Examples violating the contract | Model copies the violation, not the prose | Fix or delete the example |
| 7 | Buried contract (format stated once, mid-prompt) | Format drift on long outputs | Contract at top + trailing anchor |
| 8 | Silent conflict resolution | Unpredictable behavior when rules clash | Deviation line (§1) |
| 9 | Assembling by accretion (never deleting old rules) | Prompt grows; adherence falls | One thing per iteration; prune on every edit |
| 10 | Testing on the author's favorite case only | Overfit prompt, fails on new inputs | Golden set (agent-evaluation), full re-run after fixes |

## 6. Repair playbook

Common defect → first fix to try:

| Defect observed | First fix |
|-----------------|-----------|
| Format drifts on long outputs | Trailing anchor + parse check naming |
| Fields invented | Filler ban + null convention + trap example |
| Constraint ignored | Check hierarchy: is it L4 preference posing as L2 rule? |
| Same question, different answers | Add thresholds; remove adjectives |
| Good on one input, bad on others | Rebalance few-shot set; add boundary case |
| Output truncated mid-artifact | Contract too long or window too small — shorten contract, split output |

## Change discipline

- Change one pattern per iteration; re-test on ≥ 3 inputs.
- Keep a version note: what changed, which defect it targeted, result.
- After any single-case fix, re-run the full evaluation set — see
  `agent-evaluation` for the regression protocol.
