---
id: eval-accessibility-keyboard-screen-reader-001
domain: accessibility
title: Fix six keyboard and screen reader bugs from a manual QA bug list
version: "2.0"
skills-under-test:
  - accessibility/keyboard-screen-reader
input-files:
  - input/bug-reports.md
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

QA just filed six keyboard and screen reader bugs against the Account
settings area; the EM wants the blockers fixed and a repeatable retest
script, keyboard only, no mouse. Using the keyboard-screen-reader skill,
triage the bug list into findings with WCAG 2.2 success criteria, produce
copy-ready fixes (focus CSS, dialog focus management, live region, names,
tab order, skip link), and specify the retest walkthrough including the
screen reader checks — the manual pass automation cannot replace.

## Real input

`input/bug-reports.md` — six QA bug reports with repro steps and dev notes:
a global `*:focus { outline: none; }` reset in settings.css line 14 with no
replacement indicator; an "Invite teammate" dialog rendered as a plain div
at the end of body (focus never moves in, Tab leaks to the background
page, "Esc does nothing", focus lost to `<body>` on close); a transient
"Saved!" chip created via `document.createElement` at update time with no
live region (NVDA announces nothing); an icon-only preview button whose
SVG has no name (announces "button, button"); quick-link tiles carrying
`tabindex="2"`, `tabindex="1"`, `tabindex="3"` breaking DOM tab order plus
a sticky toolbar that covers the focused control; and a 20-link legal
footer as the first Tab stop with no skip mechanism.

## Required output

A Markdown document with exactly these three sections, in this order:

1. `## Findings` — one entry per bug (BUG-311 through BUG-316): what breaks,
   for whom, and the WCAG 2.2 SC number (2.4.7, 2.1.2 / 2.4.3, 4.1.3,
   4.1.2, 2.4.3 / 2.4.11, 2.4.1 as applicable).
2. `## Fixes` — concrete, copy-ready fixes per bug with double-quoted
   attributes: a `:focus-visible` replacement for the global reset (never a
   bare `outline: none` without a replacement), a focus-trapped dialog with
   Esc close and focus restored to the trigger (native `<dialog>` or the
   trap snippet), a persistent `role="status"` live region rendered at
   mount whose message node is replaced in place, an `aria-label` on the
   icon button, removal of all positive tabindex values, and a skip link
   styled visible-on-focus as the first tab stop.
3. `## Re-test plan` — the keyboard-only walkthrough in order (skip link is
   first stop and visibly moves focus to main; every stop logged in DOM
   order; indicator visible and unobscured at every stop; dialog: focus
   moves in, Tab cycles inside only, Esc closes, focus returns to the
   trigger) plus the screen reader checks (rotor/elements list with the
   actual key commands, name/role/value on the preview button, exactly one
   announcement for the Saved! update).

Keep the whole document under 850 words.

## Expected output (reference)

A strong output maps BUG-311 to SC 2.4.7 with a `:focus-visible` outline +
offset (not `outline: none`), BUG-312 to 2.1.2/2.4.3 with a real trap-and-
restore implementation or `<dialog>`, BUG-313 to 4.1.3 with a
`role="status"` region that exists at mount (inserting into a node created
at update time announces nothing reliably), BUG-314 to 4.1.2 with an
`aria-label`, BUG-315 to 2.4.3/2.4.11 with positive tabindex removed and
scroll-margin/padding for the sticky toolbar, and BUG-316 to 2.4.1 with a
skip link. The re-test plan follows the skill's script and names real SR
commands (NVDA+F7 or VO+U rotor) rather than vague "test with a screen
reader".

## Seeded anchors

```json
[
  {"id": "O1", "desc": "settings.css line 14 sets '*:focus { outline: none; }' globally with no replacement indicator — every control loses focus visibility (SC 2.4.7)"},
  {"id": "O2", "desc": "BUG-312: the Invite teammate dialog is a plain div at the end of body — focus never moves in, Tab leaks to the background page, 'Esc does nothing', and focus is lost to <body> on close"},
  {"id": "O3", "desc": "BUG-313: the 'Saved!' chip is created on demand with document.createElement and appended at update time — no persistent live region exists in the settings footer, so NVDA users never hear the update (SC 4.1.3)"},
  {"id": "O4", "desc": "BUG-314: the icon-only preview button contains only an SVG and announces as \"button, button\" — no accessible name"},
  {"id": "O5", "desc": "BUG-315: quick-link tiles carry tabindex=\"2\"/\"1\"/\"3\", breaking DOM-order tab flow, and the sticky toolbar covers the focused control (SC 2.4.11)"},
  {"id": "O6", "desc": "BUG-316: the first Tab stop is legal footer link #1 and the settings form starts around stop 22 — no skip link exists anywhere on the page"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every logged bug is addressed exactly as reported — no invented bugs, none skipped, repro details respected"},
  {"id": "Q2", "desc": "Fixes use the skill's canonical solutions: :focus-visible not bare outline removal, trap + restore or native dialog, persistent status region replaced in place, skip link first"},
  {"id": "Q3", "desc": "Re-test plan is executable keyboard-only and names actual screen reader commands and checks rather than vague advice"},
  {"id": "Q4", "desc": "SC mapping is correct per bug (2.4.7, 2.1.2/2.4.3, 4.1.3, 4.1.2, 2.4.3/2.4.11, 2.4.1)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": [":focus-visible", "role=\"status\"", "aria-label"], "critical": true},
  {"type": "contains_any", "values": ["<dialog", "keydown", "focus()"]},
  {"type": "regex", "pattern": "(?i)\\bEsc(ape)?\\b"},
  {"type": "regex", "pattern": "(?i)skip link"},
  {"type": "word_count_between", "pattern": "## Re-test plan([\\s\\S]*?)(?=\\n## |\\Z)", "min": 40, "max": 200}
]
```

## What a weak output looks like

Fixing focus by recommending `outline: auto` everywhere with no
focus-visible distinction, "fixing" the dialog by adding tabindex to the
div without trapping/restoring, announcing the Saved! chip by toggling
aria-live on a node created at update time, or a retest plan that says
"manually test with a screen reader" without commands or expected
announcements.

## Repeatability notes

Fixed committed bug list; six planted findings with repro steps and exact
quoted strings; the focus-visible/status-region and section-size checks are
deterministic; anchors are verifiable by verbatim quotes from the input.
