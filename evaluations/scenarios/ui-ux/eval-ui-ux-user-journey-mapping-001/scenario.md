---
id: eval-ui-ux-user-journey-mapping-001
domain: ui-ux
title: Current-state onboarding journey map from a funnel-and-verbatim evidence pack
version: "2.0"
skills-under-test:
  - ui-ux/user-journey-mapping
input-files:
  - input/onboarding-evidence-pack.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

## Task

Build the current-state journey map and user flow for Waveform's
first-run onboarding from the evidence pack
(`input/onboarding-evidence-pack.md`). Score emotion only from what the
evidence says (verbatims, tickets, observed sessions), mark inferred
scores as inferred, write falsifiable drop-off hypotheses at measured
exits, and prioritize fixes with Frequency×Severity scoring.

## Real input

`input/onboarding-evidence-pack.md` — a realistic evidence pack: a 6-step
funnel over n = 2,412 signups (78% → 71% → 48% → 41% → 33%) with per-step
notes, 12 verification-email support tickets, three interview verbatims
(V1 integration-wall frustration, V2 sample-data delight, V3
never-arrived-email), two observed sessions, a stated start/end trigger
pair, and a flagged evidence gap (no data at all on the Invite teammates
step).

## Required output

A Markdown document with exactly these sections:

1. `## Scope` — one sentence: actor + scenario + start trigger + end
   trigger, reusing the pack's start/end triggers verbatim.
2. `## Evidence pool` — one line per fact, each tagged OBSERVED or
   INFERRED; verbatim quotes kept verbatim.
3. `## Current-state journey map` — a table of 5–9 stages named with
   verbs (one user goal per stage), columns: Stage | Actions |
   Touchpoints | Verbatims | Emotion (1–5) | Drop-off. Inferred emotion
   scores are written as `~n`.
4. `## Drop-off hypotheses` — for every stage scoring ≤2 or with a
   measured exit: "We believe users leave because [cause]; verify via
   [metric or interview question]."
5. `## User flow` — one mermaid `flowchart TD` block: rectangles S1…,
   decision diamonds with ≥2 labeled exits, named exits E1… in `(( ))`
   plus one named success node, drop-off edges annotated with the
   measured percentages, ≤15 nodes.
6. `## Priority fixes` — Frequency (1–3) × Severity (1–3) score per pain
   point; fixes scoring ≥6 first; each fix attached to a stage, not a
   screen.

## Expected output (reference)

A strong output: a 6-stage map (Sign up → Verify email → Create
workspace → Connect data → Build first chart → Share dashboard) whose
emotion scores come only from V1–V3/OBS/tickets (Connect = 2 from the
"wall of 31 integration logos" verbatim; Build first chart = 5 from
"showed my boss the same afternoon"; Invite-style steps without evidence
marked `~3` INFERRED); falsifiable hypotheses at Verify (12 tickets,
V3) and Connect (71%→48%); a mermaid flow with annotated exits like
`|22% exit|`; and Frequency×Severity scores putting Connect data first
(≈555 people/30 days).

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Largest measured drop-off is Data source connected: 71% -> 48% with median time on step 14 minutes — the map's Connect stage must carry this drop-off and anchor a falsifiable hypothesis"},
  {"id": "O2", "desc": "Emotion at Connect must be scored from verbatim V1 — 'wall of 31 integration logos in no particular order' — landing at 2 (frustrated), not from the mapper's opinion"},
  {"id": "O3", "desc": "The pack states the Invite teammates step has NO verbatims, NO tickets, and NO session recordings — any emotion score there must be marked INFERRED (~3), never presented as measured"},
  {"id": "O4", "desc": "12 'verification email' tickets plus verbatim V3 ('The verification email never arrived') support the Verify stage hypothesis for the 22% who never verify"},
  {"id": "O5", "desc": "Verbatim V2 ('a chart to show my boss the same afternoon') makes the Build first chart stage a 5 (delighted) — evidence-sourced scoring, not empathy"},
  {"id": "O6", "desc": "End trigger 'first dashboard shared with a teammate OR abandoned >24 h' with only 33% reaching the final step — the scope sentence must carry both trigger endpoints, not a vague 'onboarding'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "5–9 verb-named stages, each one user goal; the map fits on one page and the flow on one mermaid block"},
  {"id": "Q2", "desc": "Every stage row has an emotion score and at least one evidence reference; inferred scores are marked ~n and tagged INFERRED in the evidence pool"},
  {"id": "Q3", "desc": "Every drop-off hypothesis is falsifiable: it names the metric or interview question that would confirm or refute it"},
  {"id": "Q4", "desc": "Mermaid follows the conventions: diamonds with ≥2 labeled exits, paths terminate in named exits or a named success node, ≤15 nodes, drop-off edges annotated with %"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Scope", "## Evidence pool", "## Current-state journey map", "## Drop-off hypotheses", "## User flow", "## Priority fixes"], "critical": true},
  {"type": "contains_all", "values": ["mermaid", "flowchart TD"]},
  {"type": "regex_count", "pattern": "OBSERVED|INFERRED", "min": 4, "case_insensitive": false},
  {"type": "regex", "pattern": "We believe[^\\n]*verify (?:via|by)", "case_insensitive": false},
  {"type": "regex_count", "pattern": "\\bE\\d\\b", "min": 2, "case_insensitive": false}
]
```

## What a weak output looks like

A 10+ stage map that mirrors screens instead of user goals; emotion
scores assigned "how users must feel" with no evidence refs; presenting
the Invite step as measured; hypotheses that restate the drop-off ("users
leave because it's hard") without a verification metric; a mermaid
diagram with unlabeled diamond exits or no exit nodes; fixes listed per
screen with no Frequency×Severity score.

## Repeatability notes

Evidence pack is committed and hashed; funnel percentages, verbatims, and
the evidence gap are fixed strings. Format checks verify section
structure, mermaid presence, OBSERVED/INFERRED tagging, hypothesis
format, and named exits deterministically.
