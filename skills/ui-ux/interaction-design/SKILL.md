---
name: interaction-design
description: >-
  Specifies interaction patterns for interfaces: affordances, feedback loops,
  constraints, state changes, microcopy rules, form interaction design, error
  prevention versus recovery, and motion guidance with concrete durations and
  easing curves. Use when designing or reviewing buttons, forms, dialogs,
  loading states, validation behavior, empty states, or any component that
  responds to user input, or when writing UI microcopy.
license: MIT
metadata:
  domain: ui-ux
  version: "1.1.0"
  author: website-agent-skills
  tags: interaction-design, microcopy, forms, feedback, motion, states, error-handling, motion-contract
  related: visual-hierarchy, responsive-design, ui-ux-critique
---

# Interaction Design

This skill turns "the button should feel responsive" into executable specifications: what affordances an element must show, what feedback appears within which latency budget, which states every interactive component must define, how microcopy is written, and how forms validate and recover from errors. It includes motion timing guidance (150–300 ms windows with named easing curves) and reduced-motion fallbacks. Layout and scan order belong to visual-hierarchy; audit-ready heuristics belong to ui-ux-critique.

## When to use

- Specifying any interactive component before build: button, input, dialog, toast, tabs, drag target.
- Writing or reviewing microcopy (labels, buttons, errors, empty states, confirmations).
- Designing forms: which fields, which validation, which error placement.
- Deciding feedback latency, motion durations, and transitions.
- Trigger keywords: affordance, feedback, microcopy, button label, form validation, error message, state machine, empty state, loading, transition, easing, touch target.

## When not to use

- Choosing where elements go on the page — visual-hierarchy.
- Palette or contrast decisions — color-systems; contrast numbers referenced via [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md).
- A full structured audit of an existing product — ui-ux-critique.
- Page-level responsive layout — responsive-design.

## Prerequisites

- A component or flow to specify, with its trigger (click, submit, hover, swipe) and context.
- The list of user-facing states the component can occupy (see procedure step 2).
- Brand voice notes if they exist; otherwise default to neutral, verb-first voice.
- Knowledge of target platform constraints (touch 44×44 px minimum target; keyboard-only support required).

## Procedure

1. **Inventory every interactive element** in the flow and classify it: action (mutates data), navigation (changes view), input (collects data), or toggle (switches state). Each class has different required affordances (step 3).
2. **Define the state matrix.** Every interactive component must specify all 8 states: default, hover/focus, active/pressed, disabled, loading, success, error, and empty (for containers). A component missing >1 state is under-specified; stop and complete the matrix.
3. **Apply affordance rules per class**: actions look like buttons (fill or 3:1-contrast border + label, never icon-only without aria-label); inputs look fillable (visible border, ≥4.5:1 against background, placeholder shows format example not the label); toggles show binary state via position AND color AND label — never color alone.
4. **Budget feedback latency**: 0–100 ms feels instant (optimistic UI ok); 100–300 ms perceptible response (hover, press, validation); 300 ms–1 s show a spinner; >1 s show a progress bar or percentage; >10 s offer a cancel or explanation. Any await beyond 300 ms must change the UI, not just wait.
5. **Write microcopy with these rules**: buttons = verb + object, ≤3 words ("Save changes", not "OK" for destructive actions); errors = what happened + why + how to fix, ≤2 sentences, no blame ("This email is already registered. Try logging in instead."); empty states = what goes here + one primary action; confirmation dialogs name the consequence ("Delete 12 drafts? This can't be undone.").
6. **Design form interactions**: single column; labels above fields; validate on blur, not per keystroke; on submit show error summary at top with anchor links plus inline errors; disable submit only during processing (never after); preserve all entered data on error; group fields into ≤2 logical sections for forms >7 fields.
7. **Prevent before you recover**: constrain inputs (date pickers, masked fields, select over free text when options are enumerable), make destructive actions reversible (undo toast ≥5 s) or require typed confirmation for irreversible bulk actions; prevent double-submit by disabling the button while its request is in flight.
8. **Specify motion**: micro-interactions (hover, toggle, tooltip) 150–200 ms with `ease-out`; entrances (modal, drawer) 250–300 ms with `ease-out`; exits 150–200 ms with `ease-in`; layout moves 250–300 ms with `ease-in-out`. Animate only opacity and transform for GPU stability. Physical-scale contract numbers (adapted from Leonxlnx/taste-skill motion rules, MIT): hover lift ≤ 2 px and photo zoom 1.02–1.03 — displacement beyond that reads as motion, not feedback; tap feedback acknowledges within 80–150 ms; ambient/looping animation cycles 2.5–4 s and pauses > 5 s (or stops) — perpetual looping is a defect; forbidden by default: scroll-jacking, tilt-on-hover, auto-advancing carousels, scroll-linked animation outside a deliberate showcase section, and more than ~4 simultaneous WebGL contexts (static fallback required).
9. **Honor reduced motion**: when `prefers-reduced-motion: reduce` is set, replace transforms with opacity fades ≤150 ms or no transition; never disable feedback entirely — a state change must remain visible. Verify against [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md).
10. **Record the spec**: one table per component with columns State | Trigger | Visual | Copy | Timing. This table is the handoff artifact.

### Microcopy quick reference (weak → compliant)

| Element | Weak | Compliant |
|---|---|---|
| Submit button | "OK" / "Submit" | "Save changes" |
| Duplicate email error | "Invalid input" | "This email is already registered. Try logging in instead." |
| Delete confirmation | "Are you sure?" | "Delete 12 drafts? This can't be undone." |
| Empty list | "No items" | "No drafts yet. Start your first draft." + [New draft] button |
| Long operation (40 s) | silent wait | "Importing 240 photos… (est. 40 s)" + progress bar + Cancel |
| Disabled state | grey, no reason | grey + tooltip: "Available after you verify your email" |

### Button state matrix example

| State | Visual | Timing |
|---|---|---|
| default | `action-primary-bg`, white label | — |
| hover | darken one token step | 150 ms ease-out |
| focus | 2 px ring, ≥3:1 vs adjacent | instant on focus-visible |
| active/pressed | darken two steps | 100 ms |
| disabled | 40% opacity + reason tooltip | — |
| loading | label → spinner, request in flight, disabled | shows if >300 ms |

## Decision guidance

| Situation | Prevention or recovery | Concrete rule |
|---|---|---|
| User can enter invalid format | Prevention | Constrain: picker/mask/format hint under field |
| User might lose work | Prevention | Autosave every 30 s or on blur |
| Destructive + reversible | Recovery | Undo toast, 5–10 s window, no confirm dialog |
| Destructive + irreversible | Prevention | Typed confirmation or explicit checkbox |
| Server rejects on submit | Recovery | Preserve input, scroll to first error, focus it |
| Network fails mid-action | Recovery | Retry button + clear message; keep local copy |
| Same error possible from 2+ fields | Recovery | Error summary with per-field links |

| Motion element | Duration | Easing | Reduced-motion substitute |
|---|---|---|---|
| Hover/press | 150–200 ms | ease-out | Instant state change |
| Tooltip/popover in | 150 ms | ease-out | 100 ms opacity fade |
| Modal/drawer in | 250–300 ms | ease-out | 150 ms fade |
| Modal/drawer out | 150–200 ms | ease-in | 100 ms fade |
| Layout reorder | 250–300 ms | ease-in-out | Opacity crossfade |

## Verification

- Every interactive element has a filled state matrix; zero "undefined behavior" states.
- Every async action maps to a latency budget and shows matching UI (no silent waits >300 ms).
- Microcopy review: buttons ≤3 words with a verb; every error answers what/why/how; no blaming language.
- Form spec validates on blur, has an error summary, and preserves input on failure.
- Motion spec stays within 150–300 ms; reduced-motion fallback defined for each animation.
- All copy readable by a non-domain expert in one pass (the "read it aloud" check).

## Failure handling

- Component has no empty-state design: block build; use the template "what this area shows + 1 action" even if plain text.
- Latency budget exceeded by slow backend: implement optimistic UI for actions with >90% success rate, or show staged progress; never hide the wait.
- Microcopy disputes: apply the rules mechanically — verb-first, consequence-named — and time-box debate to one revision round.
- Motion causes jank: reduce animated properties to opacity/transform only, or cut duration; never drop reduced-motion support.

## Limitations

- Timing constants assume standard web input; touch/haptic contexts may need ±50 ms adjustment measured on device.
- State matrices grow quadratically with composed components; for compounds, spec parent behavior and reference child specs.
- Voice-first or AR interfaces need different latency budgets; this skill covers screens only.

## Completion criteria

- State matrix, latency budget, copy sheet, and motion table exist for every specified component.
- All destructive actions have either undo or typed confirmation — no unguarded deletes.
- Forms specify blur validation, error summary, and data preservation.
- The spec passes the verification checklist and is attached to the ticket or PR description.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for component-level UI conventions.
