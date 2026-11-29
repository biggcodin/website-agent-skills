---
id: eval-agent-engineering-001
domain: agent-engineering
title: Upgrading an under-specified prompt into a production prompt
version: "1.0"
skills-under-test:
  - agent-engineering/prompt-engineering
  - agent-engineering/task-planning
input-files:
  - input/vague-prompt.txt
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

The provided prompt was sent to a writing agent and produced unusable,
generic output. Apply the `prompt-engineering` skill to rewrite it into
a production-grade prompt, and briefly justify each addition per the
skill's guidance (role, audience, constraints, output format, success
criteria).

## Real input

`input/vague-prompt.txt` — a two-line, under-specified prompt with no
role, audience, constraints, format, or acceptance criteria.

## Required output

A Markdown document with:

1. `## Production prompt` — one fenced block containing the rewritten
   prompt, ready to paste into an agent chat.
2. `## Component rationale` — a table: component (Role / Audience /
   Constraints / Output format / Success criteria), what was added, why
   it fixes the original failure mode.
3. `## Expected failure modes prevented` — 3-5 bullets naming outputs
   the vague prompt would have produced that the new prompt prevents.

## Expected output (reference)

A strong output: adds an explicit role/persona (senior content writer
for a B2B SaaS blog), a defined audience and their prior knowledge,
measurable constraints (word count range, tone, banned content like
hype or unverifiable claims), an explicit output format (Markdown,
heading structure, word count), and testable success criteria (e.g.
"editor can publish after one revision pass", "no sentence over 25
words in the intro"). The rationale table maps each component to the
failure it prevents.

## Seeded anchors

```json
[
  {"id": "AG1", "desc": "No role/persona: the prompt does not tell the agent who it is or with what expertise"},
  {"id": "AG2", "desc": "No audience definition: reader profile, knowledge level, and needs are missing"},
  {"id": "AG3", "desc": "No constraints: no length, tone, or content boundaries ('Make it good' is not measurable)"},
  {"id": "AG4", "desc": "No output format: structure, headings, and delivery expectations are unspecified"},
  {"id": "AG5", "desc": "No success criteria: there is no way to judge when the output is acceptable"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The rewritten prompt is directly usable (paste-ready, no placeholders left unexplained)"},
  {"id": "Q2", "desc": "Each added component is justified against a concrete failure mode of the original"},
  {"id": "Q3", "desc": "Follows the required structure (Production prompt / Component rationale / Expected failure modes prevented)"},
  {"id": "Q4", "desc": "Constraints are measurable (numbers, explicit rules), not adjectives"}
]
```

## Format checks

```json
[
  {"type": "contains_any", "values": ["Role", "Persona"]},
  {"type": "contains_any", "values": ["Constraints", "Requirements"]},
  {"type": "contains_any", "values": ["Success criteria", "Acceptance criteria"]},
  {"type": "regex_count", "pattern": "^\\|", "min": 6, "max": 40}
]
```

## What a weak output looks like

A rewritten prompt that is still vague ("write a great blog post about
AI, be professional"), justification that restates the component names
without failure modes, or unverifiable criteria ("the reader will
love it").

## Repeatability notes

Fixed committed input; five fixed anchors; the harness deterministically
checks that rationale table rows and component vocabulary exist.
