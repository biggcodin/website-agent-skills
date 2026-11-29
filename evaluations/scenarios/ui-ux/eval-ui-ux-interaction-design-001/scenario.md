---
id: eval-ui-ux-interaction-design-001
domain: ui-ux
title: Interaction review of a dev-written spec with "Are you sure?" deletes, a silent 40-second import, and 600 ms zoom-bounce
version: "2.0"
skills-under-test:
  - ui-ux/interaction-design
input-files:
  - input/spec-draft.md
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

A backend engineer wrote the interaction spec for Cadence's "Projects & invitations" area; it ships unguarded deletes, a silent 40-second import, keystroke validation that clears user input, and 600 ms zoom-bounce motion. Using the interaction-design skill, review `input/spec-draft.md` and produce the corrected executable specification: complete state matrices for every interactive component, latency-budgeted feedback, compliant microcopy, error recovery rules, a motion spec with reduced-motion fallbacks, and prevention-vs-recovery decisions for the destructive actions. Every undefined behavior must end up defined.

## Real input

`input/spec-draft.md` (~45 lines) — the dev draft: an invite form with placeholder-only labels ("e.g. dana@company.com"), validation on every keystroke, the error "Invalid input" shown as a 3-second toast, all fields cleared on failed submit, an "OK" submit button disabled with no visible reason, success silent, states listed as "default, hover... we'll add the rest if QA complains"; a ~40-second import with the button left enabled (double-submit observed twice), "the request just takes a while", and no visible success; "Are you sure?" + "OK" confirm dialogs for permanent single and bulk (up to 200 projects) deletes with no undo and no typed confirmation; "No items" empty state; 600 ms zoom-bounce dialogs, 400 ms hover fades, and reduced motion skipped.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## State matrices` — one table per component (invite form field, import button, delete dialog) with columns State | Trigger | Visual | Copy | Timing, covering all 8 states (default, hover/focus, active/pressed, disabled, loading, success, error, empty for containers) — every currently undefined state gets a row.
2. `## Latency budgets` — each async action mapped to its band (0-100 ms / 100-300 ms / 300 ms-1 s / >1 s / >10 s) with the matching UI: the 40-second import gets a progress bar with estimate and a Cancel; submit shows a spinner only past 300 ms; the button is disabled while its request is in flight (double-submit fix).
3. `## Microcopy rewrites` — a weak → compliant table for every planted string: "OK" (destructive confirm), "Are you sure?", "Invalid input", "No items", the disabled-button reason — following the rules (verb + object ≤3 words; errors state what happened + why + how to fix, ≤2 sentences, no blame; empty states = what + one primary action).
4. `## Error recovery` — blur validation replacing per-keystroke validation; an error summary at the top with anchor links plus inline errors; preservation of all entered data on failure; focus moves to the first error.
5. `## Motion & reduced motion` — durations and named easing per element within the 150-300 ms windows (entrances/exits/hover), only opacity/transform animated, and a reduced-motion substitute for each animation that keeps the state change visible.
6. `## Prevention decisions` — for each destructive action: reversible (undo toast, 5-10 s window, no confirm dialog) vs irreversible (typed confirmation for the 200-project bulk delete), plus the constraint-based prevention choices (select over free text where enumerable, masked/format-hinted email validation).

## Expected output (reference)

A strong output completes the state matrices (e.g. the delete dialog's primary button becomes "Delete project" / "Delete 200 projects" with typed confirmation for bulk; the import button gains loading (label → spinner past 300 ms, disabled in flight), success ("900 projects imported"), and failure states; the invite field gains focus, error ("This email is already registered. Try logging in instead."), and disabled-with-reason ("Available after you verify your email") rows), maps the import to the >1 s band with a progress bar + Cancel, rewrites all planted copy, replaces keystroke validation with blur validation plus an anchored summary with input preserved, specs 150-200 ms ease-out hovers and 250-300 ms ease-out entrances with 150 ms opacity fades under reduced motion, and chooses undo toast for single delete vs typed confirmation for bulk.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Both delete flows confirm with only 'Are you sure?' and an 'OK' button, and the bulk delete of up to 200 projects is permanent with neither typed confirmation nor undo — irreversible destructive actions need typed confirmation (and single deletes an undo toast), with the consequence named"},
  {"id": "O2", "desc": "The ~40-second import shows nothing while running ('the request just takes a while'), leaves the button enabled (double-submit observed twice), and has no visible success or failure — latency budgets require progress feedback past 1 s, cancel past 10 s, and in-flight disable"},
  {"id": "O3", "desc": "Planted microcopy: 'OK' as the destructive confirm button, 'Invalid input' as the duplicate-email error, 'No items' as the empty state, and a disabled button with no visible reason ('tooltip later, we didn't have the copy') — each must be rewritten per the microcopy rules"},
  {"id": "O4", "desc": "Validation runs on every keystroke, errors vanish as a 3-second toast with no summary, and 'the dialog re-mounts on error' so all entered data is cleared — must become blur validation + anchored error summary + preserved input + focus on first error"},
  {"id": "O5", "desc": "The spec's states are 'default, hover' with the note 'we'll add the rest if QA complains' — the state matrix is incomplete; all 8 states per component must be specified with trigger, visual, copy, and timing"},
  {"id": "O6", "desc": "Motion is a 600 ms zoom-bounce dialog and 400 ms hover fade with reduced motion skipped ('nobody asked') — must be re-specced within the 150-300 ms windows with named easing and a reduced-motion fallback that keeps state changes visible"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "State matrices use State | Trigger | Visual | Copy | Timing and leave zero undefined behaviors; loading/success/error/empty rows exist for every component"},
  {"id": "Q2", "desc": "Every async action maps to the correct latency band with matching UI, and double-submit is prevented by in-flight disable"},
  {"id": "Q3", "desc": "Rewritten copy passes the read-aloud standard: verb-first buttons, consequence-named confirmations, what/why/how errors, no blame"},
  {"id": "Q4", "desc": "Prevention vs recovery follows the decision table: undo toast (5-10 s) for reversible single delete, typed confirmation for irreversible bulk delete, constrained inputs where enumerable"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## State matrices", "## Latency budgets", "## Microcopy rewrites", "## Motion & reduced motion", "## Prevention decisions"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?m)^\\|\\s*(default|hover|focus|active|pressed|disabled|loading|success|error|empty)\\b", "min": 8, "max": 150, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(150|200|250|300)\\s*ms", "min": 3, "max": 80, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)ease-(out|in-out|in)\\b", "min": 2, "max": 60, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)reduced[- ]motion", "min": 1, "max": 30, "case_insensitive": false}
]
```

## What a weak output looks like

Adding a second confirm dialog for bulk delete instead of typed confirmation; keeping "Are you sure?" but styling the button red; a spinner for the whole 40-second import with no progress or cancel; rewriting only the button label and leaving placeholder-as-labels, keystroke validation, and cleared fields in place; halving the animation to 300 ms with no easing named and reduced motion still skipped; matrices that stop at default/hover/loading.

## Repeatability notes

Fixed committed spec draft; every planted defect is quoted verbatim in the anchors; latency bands, state counts, motion windows, and microcopy rules are measurable from the skill; five fixed anchors; format checks are deterministic.
