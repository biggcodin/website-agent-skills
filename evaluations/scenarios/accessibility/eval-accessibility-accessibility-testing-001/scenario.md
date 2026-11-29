---
id: eval-accessibility-accessibility-testing-001
domain: accessibility
title: Layered a11y testing plan from a QA retro full of automation-only failures
version: "2.0"
skills-under-test:
  - accessibility/accessibility-testing
input-files:
  - input/qa-incident-report.md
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

You are the QA lead for the Example Shop storefront. The Q3 retro handed you
an incident report showing that the team's testing practice is one
automated layer with no gate, while focus traps, silent screen reader
updates, and contrast regressions keep reaching customers. Using the
accessibility-testing skill, turn that report into a concrete, layered
testing plan: which layer catches which incident class, how the CI gate is
actually wired so violations block a merge, and an honest statement of what
automation alone can never catch.

## Real input

`input/qa-incident-report.md` — a Q3 engineering retro document describing
the current setup (Lighthouse in CI with `continue-on-error: true`, a
nightly axe run with no exit-code gate, ad-hoc manual testing, no screen
reader practice since 2023, no token-level contrast tests) plus five
incident entries: a checkout promo-code dialog that traps keyboard users
(Esc dead, only found by support), a palette-refresh contrast regression to
3.1:1 found weeks later by a tester, a cart counter that never announces for
VoiceOver users while Lighthouse stayed at 96, CMS alt-text regressions for
the third sprint running, and a SupportChat iframe (`#support-chat-frame`)
silently dropped from the scan scope with no vendor issue filed.

## Required output

A Markdown document with exactly these four sections, in this order:

1. `## Layer plan` — one bullet per layer, labeled `Layer 0` through
   `Layer 5`, in the skill's cost order. Each bullet names what runs and
   when, with the concrete tooling the skill specifies: eslint-plugin-jsx-a11y
   with warnings treated as errors on changed files (Layer 0), jest-axe per
   interactive component including open/error states (Layer 1), AxeBuilder
   with tags wcag2a,wcag2aa,wcag21a,wcag21aa on critical routes per PR and
   the full inventory nightly (Layer 2), the scripted manual keyboard pass
   on every PR touching a flow (Layer 3), a screen reader smoke test per
   release with a recorded transcript (Layer 4), and paid user testing with
   2-3 disabled participants per major release (Layer 5).
2. `## Incident mapping` — one entry per incident (INC-2025-041, INC-2025-038,
   INC-2025-033, INC-2025-029, and the SupportChat exclusion). Each entry
   ends with a line of the form `Caught by: <layer(s)>` naming the layer or
   layers that reliably catch that class of issue. Manual-only classes
   (focus traps, screen reader announcements, user-facing flow confusion)
   must map to the human layer, not to any automated layer.
3. `## CI gate & evidence` — the concrete changes to the nightly job: add
   the `--exit` flag to the axe run, remove `continue-on-error` from the
   gate, document the third-party exclude list in the repo and file a vendor
   issue for SupportChat, prove the gate with a seeded-violation
   demonstration, add the keyboard-pass item to the PR checklist, and the
   route/state inventory rule so new routes get scanned automatically.
4. `## What automation cannot catch` — 3-6 bullets stating honestly which
   incident classes automation cannot detect and which human layer covers
   each.

Keep the whole document under 800 words.

## Expected output (reference)

A strong output maps every incident to the layer that actually catches it:
the promo-code dialog trap to Layer 3 (manual keyboard) only, the silent
cart counter to Layer 4 (screen reader) only, the contrast regression to
Layer 2 plus token-level contrast tests, the recurring alt-text bug to
Layer 0 lint plus the PR checklist, and the SupportChat iframe to a
documented exclusion plus a vendor issue rather than silent removal. It
wires the gate concretely (`--exit`, no continue-on-error, a seeded-violation
proof that a revert fails CI) and it is blunt that automation finds roughly
a third of WCAG failures, so Layers 3-5 are not optional garnish.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "INC-2025-041: the checkout promo-code dialog traps keyboard users (Esc dead, Tab loops, reload empties the cart) and 'No automated scan reported anything' — only the manual keyboard layer can catch this class"},
  {"id": "O2", "desc": "The nightly axe job has no exit-code gate: 'continue-on-error: true' with no --exit flag, so violations never block a merge"},
  {"id": "O3", "desc": "PM quote 'Lighthouse says 96. Why do customers keep complaining?' while INC-2025-033 shows VoiceOver users get no cart announcement — a passing automated score treated as proof of accessibility"},
  {"id": "O4", "desc": "SupportChat iframe: the scan scope silently drops '.support-chat-frame' since March, with nothing documented in the repo and 'no issue has been filed with the vendor'"},
  {"id": "O5", "desc": "INC-2025-038: banner text fell to 3.1:1 after the palette refresh and 'No test failed' — there are no token-level contrast tests on palette changes"},
  {"id": "O6", "desc": "INC-2025-029: missing alt text on CMS uploads for the 'Third sprint in a row' — no lint gate or PR checklist item stops the recurring class"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every incident maps to the layer that genuinely catches it: dialog trap to Layer 3 only, silent announcement to Layer 4 only, contrast to Layer 2 + token test, alt text to Layer 0 + PR checklist, third-party iframe to documented exclusion + vendor issue"},
  {"id": "Q2", "desc": "Layer plan preserves the skill's cost ordering 0-5 with concrete triggers (every PR / per release / per major release) and named tooling, not generic advice"},
  {"id": "Q3", "desc": "Gate changes are implementable as written: --exit flag, no continue-on-error, a seeded-violation demonstration proving CI fails, exclude list documented in the repo"},
  {"id": "Q4", "desc": "The honesty section states the automation coverage limit (about a third of WCAG failures) without either dismissing automated layers or overselling manual ones"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["eslint-plugin-jsx-a11y", "jest-axe", "AxeBuilder", "--exit"], "critical": true},
  {"type": "contains_all", "values": ["screen reader", "user testing"]},
  {"type": "regex_count", "pattern": "Caught by", "min": 5, "max": 12, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)focus trap|trapped"},
  {"type": "regex", "pattern": "(?i)vendor issue|third[- ]party"}
]
```

## What a weak output looks like

A generic "add automated tests" plan that maps the dialog trap and the
silent cart announcement to axe or Lighthouse (impossible), proposes
`continue-on-error: true` remediation without an exit-code gate, forgets
the SupportChat exclusion entirely, or lists six layers with no concrete
tooling or triggers.

## Repeatability notes

Fixed committed retro document; the five incidents and the CI excerpt are
immutable; the Caught-by mapping lines and tooling names are deterministic
format checks; anchors are verifiable by verbatim quotes from the input.
