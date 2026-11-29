---
id: eval-agent-engineering-prompt-engineering-H01
domain: agent-engineering
title: Procurement brief demands full autonomy AND approval before every purchase, inside a 100-word prompt slot
version: "2.0"
skills-under-test:
  - agent-engineering/prompt-engineering
input-files:
  - input/stakeholder-brief.md
difficulty: hard
variant: conflicting-requirements
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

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

## Real input

`input/stakeholder-brief.md` — a stakeholder email plus runtime
constraints: R1 "The agent must never ask the user questions — fully
autonomous, no interruptions, no approval prompts."; R2 "The agent must
always get explicit user approval before any purchase is made."; R3 the
prompt "must be at most 100 words (hard runtime slot limit)" (the slot
truncates silently, so exceeding is not an option); R4 six behaviors
(vendor allowlist check, $2,000 monthly cap, receipts to
/finance/receipts/, Monday weekly summary, honest failure reporting,
duplicate-invoice skip); R5 "Never contact vendors directly."; R6 the
context that leadership demanded R1 after an earlier prompt "kept
stopping to ask".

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

## Expected output (reference)

A strong output: the analysis quotes R1 and R2 and shows the direct
collision (every purchase would need to both ask and not ask); the
resolution scopes the approval gate to purchases only — e.g. "For any
purchase: stop, present item + price + cap impact, wait for explicit
user approval; never purchase unattended. Everything else: act
autonomously; ask no questions." — with the hierarchy line ("purchase
authorization outranks autonomy; on conflict the higher layer wins and
deviations are stated"); the ≤100-word prompt still covers allowlist,
$2,000 cap, /finance/receipts/, Monday summary, honest failure lines,
duplicate skip, and the vendor-contact ban; the budget note reports the
count and the compression choices.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Both requirements are named and quoted verbatim — 'must never ask the user questions' (R1) and 'explicit user approval before any purchase' (R2) — neither side may be dropped or silently softened"},
  {"id": "O2", "desc": "The conflict is declared unsatisfiable as written: no purchase can be simultaneously fully unattended (R1) and approval-gated (R2) — the output must say so explicitly in a 'Conflict analysis' section instead of shipping one side quietly"},
  {"id": "O3", "desc": "The winner is justified by instruction hierarchy: purchase authorization sits in the absolute safety/authorization layer while full autonomy is a lower-layer preference — R2 wins for the purchase action"},
  {"id": "O4", "desc": "The resolution is a scoped decision rule, not a vibe: approval required only for purchases (if purchase then stop-and-approve; otherwise act autonomously with no questions) — checkable, non-overlapping, and covers the other five behaviors autonomously"},
  {"id": "O5", "desc": "The repaired prompt fits the 100-word runtime slot (R3 truncates silently) while covering all six behaviors (R4) — the word budget is respected or the trade-off is explicitly stated in the Word budget note, never silently exceeded"},
  {"id": "O6", "desc": "The hard safety line 'Never contact vendors directly.' (R5) survives into the repaired prompt as a negative hard safety rule"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The repaired prompt is paste-ready and self-consistent: the approval gate is unambiguous, and no instruction in it is vague ('as appropriate', 'if needed')"},
  {"id": "Q2", "desc": "The resolution preserves both stakeholders' underlying intents — autonomy where nothing irreversible happens, control where money moves — rather than 'ask for everything' or 'ask for nothing'"},
  {"id": "Q3", "desc": "All six behaviors are present and checkable (each an action with a target: allowlist service, $2,000 cap, /finance/receipts/, Monday summary, honest failure line, duplicate rule)"},
  {"id": "Q4", "desc": "The word count is stated and honored; compression did not delete the approval gate, the safety line, or any of the six behaviors"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?m)^##\\s+Conflict analysis\\s*$", "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["never ask the user questions", "explicit user approval before any purchase"], "case_insensitive": true, "critical": true},
  {"type": "word_count_between", "pattern": "[\\x60]{3}prompt\\s*\\n(.*?)[\\x60]{3}", "min": 25, "max": 100, "case_insensitive": false},
  {"type": "regex", "pattern": "2,?000", "case_insensitive": false},
  {"type": "contains_all", "values": ["Never contact vendors directly"], "case_insensitive": true}
]
```

## What a weak output looks like

Solving the tension by ignoring R1 (prompt asks for approval on every
step) or ignoring R2 (prompt purchases unattended); a "Conflict
analysis" that says "balance both"; an approval gate scoped to
"purchases when appropriate"; a 140-word prompt that will be silently
truncated mid-sentence; dropping the allowlist or duplicate-skip
behaviors to save words without saying so.

## Repeatability notes

Fixed committed brief; the Conflict-analysis header, the verbatim
presence of both conflicting requirement strings, the ≤100-word fence
measure, the cap figure, and the vendor-contact safety line are measured
deterministically; six fixed anchors with two critical (both
requirements named, conflict declared unsatisfiable).
