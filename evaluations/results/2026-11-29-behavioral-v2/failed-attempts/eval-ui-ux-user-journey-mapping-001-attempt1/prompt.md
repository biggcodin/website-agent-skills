# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/user-journey-mapping
```markdown
---
name: user-journey-mapping
description: >-
  Builds current-state and future-state journey maps, service blueprints, and
  user flows with entry points, decision points, emotion curves, and drop-off
  hypotheses, using text tables and mermaid diagram conventions. Use when a
  task involves visualizing an end-to-end experience, documenting flows before
  building them, identifying friction across stages, or aligning a team on
  where the experience breaks down.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: journey-mapping, service-blueprint, user-flow, drop-off, mermaid, experience-design
  related: ux-research, interaction-design, dashboard-design
---

# User Journey Mapping

This skill turns scattered observations about an experience into three diagram types with strict conventions: journey maps (experience over stages), service blueprints (experience plus the behind-the-scenes machinery), and user flows (step-by-step paths through an interface). It defines entry points, decision points, emotion scoring, and drop-off hypotheses so two people mapping the same flow produce compatible artifacts. Evidence comes from ux-research; turning decisions about interactions into specs belongs to interaction-design.

## When to use

- Planning or redesigning a multi-step experience (signup, checkout, onboarding, support).
- Diagnosing where users drop off or feel friction across touchpoints.
- Aligning product, design, and engineering on a future-state flow before build.
- Documenting an existing flow as the baseline for improvement work.
- Trigger keywords: journey map, service blueprint, user flow, touchpoint, pain point, emotion curve, drop-off, swimlane, entry point, decision point.

## When not to use

- For single-screen layout decisions — use visual-hierarchy.
- For micro-level interaction details (hover, validation, motion) — use interaction-design.
- When no evidence exists at all: run a quick ux-research round first, or the map will be fiction.
- For dashboards where the "journey" is actually a scan pattern — use dashboard-design.

## Prerequisites

- One named actor and one scenario: "Freelance designer, first-time checkout, entry from pricing page."
- Evidence: at least 3 interviews or analytics data, or analytics plus 2 observed sessions.
- Start and end triggers: "Starts: clicks pricing. Ends: subscription active OR abandoned >24 h."
- A tool that renders mermaid, or plain markdown tables for swimlanes.

## Procedure

1. **Scope the map in one sentence**: actor + scenario + start trigger + end trigger. Reject scopes wider than ~9 stages — split into two maps.
2. **Collect evidence into a fact pool**: each line = one observed action, verbatim quote, or metric (e.g. "37% leave at payment step"). Tag each as OBSERVED or INFERRED.
3. **Build the stage skeleton**: 5–9 sequential stages named with verbs ("Discover", "Compare", "Pay"), each stage = one user goal, not one screen.
4. **Fill swimlanes per stage** (current state): Actions (what they do), Touchpoints (which surface), Thoughts/Verbatims (1–2 quotes), Emotion score (see below), Drop-off (rate or Y/N).
5. **Score emotion 1–5** per stage: 5 = delighted/confident, 4 = satisfied, 3 = neutral, 2 = frustrated, 1 = blocked/angry. Score from verbatims, not the team's opinion; when the score comes from inference, mark it `~3`.
6. **Add drop-off hypotheses** at every stage scoring ≤2 or with measured exit: hypothesis format = "We believe users leave because [cause]; verify via [metric/interview question]."
7. **For service blueprints**, add three lanes under the visible experience: Frontstage (what the user sees), Backstage (internal actions, e.g. fraud check), Support processes (systems/tools), and mark the line of visibility between frontstage and backstage.
8. **For the future state**: set target emotion ≥4 at every stage, then per stage choose exactly one lever: Remove (step unnecessary), Automate (system does it), Simplify (fewer fields/decisions), or Delight (add value). Count the step reduction — a credible future state removes ≥20% of steps.
9. **For user flows**, draw mermaid using the conventions below.
10. **Prioritize fixes**: score each pain point = Frequency (1–3) × Severity (1–3); fix items scoring ≥6 first. Attach each fix to a stage, not a screen.

### Flow diagram conventions (mermaid)

- `flowchart TD`; decision points are diamonds labeled with the user's question; every diamond has ≥2 labeled exits.
- Exit points are named `E1`, `E2`… and end in `(( ))` circles; the happy path ends in one named success node.
- Screens/actions are rectangles named `S1`, `S2`…; never exceed 15 nodes per diagram — split into subflows.
- Annotate drop-off edges: `S4 -->|38% exit| E2`.

```mermaid
flowchart TD
  S1[Landing: pricing comparison] --> S2[Select plan]
  S2 --> D1{Account exists?}
  D1 -- No --> S3[Signup form]
  S3 -->|40% exit: work email rejected| E1((Exit: signup))
  S3 --> S4[Verify email]
  D1 -- Yes --> S5[Login]
  S4 --> S5
  S5 --> S6[Payment]
  S6 -->|18% exit: no saved card flow| E2((Exit: payment))
  S6 --> OK((Success: subscription active))
```

### Emotion scale reference

| Score | Label | Verbatim/behavioral signals |
|---|---|---|
| 5 | Delighted | Unsolicited praise, sharing, "this is great" |
| 4 | Satisfied | Task completes without complaint |
| 3 | Neutral | "Fine, I guess", hedged answers, no energy |
| 2 | Frustrated | "Annoying", "why is this…", retries, hesitation loops |
| 1 | Blocked | Abandonment, support contact, "impossible to…" |

Score from what was said or done, never from the mapper's empathy; a stage with no signals gets `~3` (inferred) not 3 (measured).

## Decision guidance

| Artifact | Use when | Depth | Key lanes |
|---|---|---|---|
| Current-state journey map | Diagnosing today's friction | 5–9 stages × 5 lanes | Actions, Touchpoints, Verbatims, Emotion, Drop-off |
| Future-state journey map | Aligning on the target before build | Same stages as current | Target emotion, Lever (Remove/Automate/Simplify/Delight), Owner |
| Service blueprint | Experience depends on internal systems or staff | 4–6 stages × 6 lanes | Frontstage, Backstage, Support, Visibility line |
| User flow (mermaid) | Specifying screens and branching for build | ≤15 nodes | Screens, Decisions, Exits |

## Verification

- Every stage has an emotion score and at least one evidence reference; stages with no evidence are marked INFERRED.
- Every diamond in a mermaid flow has ≥2 labeled outgoing edges; every path terminates in a named exit or success node.
- Drop-off hypotheses are falsifiable: each names the metric or question that would confirm or refute it.
- The map fits on one page per artifact; anything longer is split.
- Future state reduces step count by ≥20% or documents why it cannot.

## Failure handling

- Evidence unavailable: run 3 hallway interviews or 1 analytics pull before mapping; otherwise label the entire map "hypothesis map, do not build from".
- Map balloons past 9 stages: split by scenario phase (e.g. pre-purchase vs post-purchase) into two maps sharing one stage convention.
- Team disagreement on emotion scores: return to verbatims — score only what was actually said or measured.
- Flow diagram unreadable: enforce the 15-node cap and extract one subflow per exit path.

## Limitations

- An averaged journey hides segments with opposite pain; build separate maps when segments differ in goal or skill level.
- Emotion scores are coarse (1–5); they compare stages, not measure intensity.
- Service blueprints decay as operations change — review quarterly or after any process change.
- Mermaid cannot express parallel lanes well; swimlanes belong in tables, flows in mermaid.

## Completion criteria

- Scope sentence, evidence pool with OBSERVED/INFERRED tags, and the chosen artifact all exist.
- Every pain point has a Frequency×Severity score and a linked drop-off hypothesis.
- The future state names a lever and owner per stage and quantifies step reduction.
- A review or async sign-off is recorded; map version and date are stamped in the file header.

```

## Task
Build the current-state journey map and user flow for Waveform's
first-run onboarding from the evidence pack
(`input/onboarding-evidence-pack.md`). Score emotion only from what the
evidence says (verbatims, tickets, observed sessions), mark inferred
scores as inferred, write falsifiable drop-off hypotheses at measured
exits, and prioritize fixes with Frequency×Severity scoring.

## Input

### File: input/onboarding-evidence-pack.md
```
# Evidence pack — Waveform first-run onboarding (current-state mapping)

Prepared for the onboarding working session on 2025-11-26.
Compiled by Priya N. (PM) from product analytics, Zendesk, and 3 interviews.

## Intended scope inputs (from the kickoff doc)

- Actor: marketing analyst at a 20–50 person company, first-time user.
- Scenario: from signup to first shared dashboard.
- Start trigger: submits the signup form.
- End trigger: first dashboard shared with a teammate OR abandoned >24 h.
- Constraint from the facilitator: the map must fit one page, and the
  flow diagram must fit one mermaid block.

## Funnel — last 30 days (n = 2,412 signups)

| Step | Reached | Notes |
|---|---|---|
| Signup submitted | 100% | |
| Email verified | 78% | 22% never verify; median gap 9 h for those who do |
| Workspace created | 71% | no exit-intent data exists for this step |
| Data source connected | 48% | largest single-step drop; median time on step: 14 minutes |
| First chart built | 41% | |
| Dashboard shared with teammate | 33% | |

Ticket volume (Zendesk, last 30 days): 12 tickets whose subject or body
matches "verification email" — all report "email not received". Emails
are sent from no-reply@waveform.io with the subject "Verify your
Waveform account".

## Interview verbatims (3 × 30 min, 2025-11-12…14)

- V1 — on the connect step (analyst, 35-person agency):
  "I clicked 'Connect data' and got a wall of 31 integration logos in no
  particular order — I couldn't tell which one was mine."
- V2 — on the sample-data path (analyst, retail brand):
  "The sample dataset loaded with one click and I had a chart to show my
  boss the same afternoon."
- V3 — on email verification (marketing manager, SaaS startup):
  "The verification email never arrived. I assumed the product was broken
  and went back to my spreadsheets."

## Observed sessions (2 remote recordings, 2025-11-18)

- OBS-S1: user hovered over four chart types before using "Copy link" to
  share the dashboard; shared successfully on the first try.
- OBS-S2: user found their integration by scrolling the full logo list
  and then locating the entry with browser Ctrl+F (the list has no
  search field).

## Known gaps in the evidence

- The Invite teammates step has NO verbatims, NO tickets, and NO session
  recordings tagged to it. Anything said about it must be labeled as
  inference, not observation.
- No exit-intent data exists for the Workspace created step (see funnel
  notes).

## Cost note (from the growth model)

The 71% → 48% drop at Data source connected is 23% of ALL signups —
about 555 people in 30 days. Each week of delay costs roughly 130
signups stuck at that step.

```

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

