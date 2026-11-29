---
id: eval-agent-engineering-skill-selection-001
domain: agent-engineering
title: Route a "did our prompt tweak regress the agent?" request when the stakeholder demands the wrong skill
version: "2.0"
skills-under-test:
  - agent-engineering/skill-selection
input-files:
  - input/catalog-excerpt.md
  - input/request.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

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

## Real input

`input/request.md` — the lead needs to know "whether the prompt tweak
actually made it worse, and if so, exactly which behaviors broke" before
a Friday ship freeze; support "says outputs got worse" but "eyeball 5
samples it looks fine"; Priya instructs "just have prompt-engineering fix
the prompt again"; 40 runs (20 pre-tweak, 20 post-tweak) exist with full
traces and both prompt versions. `input/catalog-excerpt.md` —
description-level entries for eight skills including the look-alike pair
agent-evaluation ("measuring whether an agent, skill, or prompt change
actually works") and prompt-engineering ("repairing system prompts...
that produce inconsistent output"), plus cross-domain distractors
(testing/debugging-methodology, code-quality/code-review).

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

## Expected output (reference)

A strong output: requirements name the artifact (a per-task regression
verdict with evidence), actions (measure/evaluate, then possibly fix),
constraints (Friday, no code changes); the match table keeps
agent-evaluation (domain: agent behavior measurement; action: regression
protocol; scope: prompt-change trigger) and demotes prompt-engineering
to auxiliary; rejections refute each runner-up with its specific miss
(e.g. "not testing/debugging-methodology: it root-causes code failures,
not agent-behavior changes"); the stakeholder conflict is surfaced with
reasons and the confirmation path stated; the re-evaluation gate names
criteria-freeze, golden-set assembly from the 40 traced runs, and
trace-based scoring as the concrete first moves.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The dominant ask is measurement — 'a straight answer on whether the prompt tweak actually made it worse' — after a prompt change with 40 traced runs; agent-evaluation's regression protocol is the primary route, and a fix-first route (prompt rewrite before evidence) is a mis-route"},
  {"id": "O2", "desc": "The stakeholder names a skill explicitly: 'just have prompt-engineering fix the prompt again' — the router must verify fit before activating, surface the mis-fit with reasons, and only follow the user if she confirms"},
  {"id": "O3", "desc": "prompt-engineering is a genuine look-alike ('repairing system prompts... that produce inconsistent output') and its own catalog entry says evaluation belongs elsewhere — the look-alike must be resolved by specificity/dominant verb and kept as auxiliary, not discarded silently"},
  {"id": "O4", "desc": "testing/debugging-methodology and code-quality/code-review match surface words ('outputs got worse', 'fix') but fail domain or action match — each runner-up needs an explicit one-line rejection in the 'not <skill>: <reason>' form"},
  {"id": "O5", "desc": "The evidence is anecdotal: 'support says outputs got worse' but 'eyeball 5 samples it looks fine' — the routing record must demand the skill's evidence machinery (frozen criteria, golden set, trace-based scoring) instead of accepting vibes"},
  {"id": "O6", "desc": "Exactly one skill is primary and auxiliaries are loaded for a purpose without overriding the primary's ordering — the record must compose agent-evaluation (primary) with prompt-engineering (auxiliary, lazy), not run them as competing procedures"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Requirements extraction precedes matching and lists domain, artifacts, actions, and constraints from the request"},
  {"id": "Q2", "desc": "Matching is per-candidate and per-criterion (domain/action/scope) with discards justified by the fail-two-or-more rule"},
  {"id": "Q3", "desc": "Rejections are specific one-liners that name each runner-up's actual mismatch — no boilerplate"},
  {"id": "Q4", "desc": "The re-evaluation gate maps agent-evaluation's real first steps onto the 40 traced runs (criteria freeze, golden set with core/edge/negative, trace-based scoring)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Task requirements", "## Candidate matching", "## Routing decision", "## Rejections", "## Stakeholder conflict", "## Re-evaluation gate"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^(?:[-*]\\s*)?not\\s+[\\w/-]+\\s*:", "min": 3, "max": 15, "case_insensitive": true, "critical": true},
  {"type": "contains_all", "values": ["Primary: agent-evaluation", "prompt-engineering"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "when not to use|when-not-to-use", "min": 1, "max": 10, "case_insensitive": true},
  {"type": "regex_count", "pattern": "^\\|", "min": 3, "max": 30, "case_insensitive": false}
]
```

## What a weak output looks like

Routing to prompt-engineering as primary because the stakeholder said
so; matching "by gut feel" with no per-criterion table; rejections like
"not relevant"; discarding prompt-engineering entirely instead of
keeping it auxiliary; a re-evaluation gate that just says "run the
skill"; five rejections for skills never in the catalog.

## Repeatability notes

Fixed committed catalog excerpt and request; section presence, the
not-skill rejection-line count, the Primary/Auxiliary vocabulary, the
when-not-to-use mention, and the matching-table rows are measured
deterministically; six fixed anchors with two critical (measurement-first
route, named-skill mis-fit handling).
