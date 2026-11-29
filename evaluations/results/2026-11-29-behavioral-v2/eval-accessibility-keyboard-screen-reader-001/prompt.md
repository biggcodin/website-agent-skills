# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: accessibility/keyboard-screen-reader
```markdown
---
name: keyboard-screen-reader
description: >-
  Verifies and fixes keyboard operability and screen reader output: tab
  order, focus management and trapping in modals, skip links, visible focus
  indicators, name/role/value of custom widgets, and live regions for
  dynamic updates. Use when testing with keyboard only, fixing focus bugs,
  or validating VoiceOver or NVDA behavior.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: keyboard, focus, screen-reader, voiceover, nvda, live-region
  related: wcag-audit, accessible-components, accessibility-testing
---

# Keyboard and Screen Reader Operability

Proves that the page is fully operable without a mouse and that screen
readers announce the right things: tab order, focus management, focus traps,
visible indicators, name/role/value, and live region announcements. This is
the manual pass that automation cannot replace (SC 2.1.1, 2.1.2, 2.4.3,
2.4.7, 4.1.2, 4.1.3).

## When to use

- Before release of any interactive flow: modal, menu, wizard, player.
- Bug reports like "tab goes somewhere invisible" or "VoiceOver reads the
  button as just 'button'".
- After adding or changing custom widgets.
- As the manual step inside a wcag-audit run.

## When not to use

- Marking up structure or forms: accessible-html and accessible-forms.
- Choosing ARIA roles/states for a new widget: accessible-components first,
  then come here to test.
- Full certification: wcag-audit owns scope, severities, and reporting.

## Prerequisites

- The running app on `http://localhost:3000` (or staging).
- macOS with VoiceOver (Cmd+F5) and/or Windows with NVDA (free) for the SR
  pass; at least one is required.
- Chrome DevTools Accessibility pane for name/role/value inspection.
- A text editor open to log stops in the tab sequence.

## Procedure

1. Keyboard-only pass — put the mouse away and walk this script:
   1. Reload; press Tab from the address bar: the first stop must be the
      skip link; activate it; focus must land on `<main>` and be visible.
   2. Tab through the whole page. Log every stop: order must follow visual
     /logical order; nothing unreachable; nothing loops unexpectedly.
   3. On every stop, the focus indicator must be visible (step 3 fixes it
      if not). Check sticky headers do not obscure focused items (2.4.11).
   4. Open a modal: focus must move into it; Tab cycles inside it only;
      Esc closes it; focus returns to the opening trigger.
   5. Operate every widget with keys only (Enter/Space, arrows per pattern).
   6. Verify no keyboard trap: every overlay is escapable (SC 2.1.2).
2. Make focus visible — never remove outlines without a replacement:

   ```css
   /* Keep focus obvious; prefer :focus-visible so mouse clicks stay clean */
   :focus-visible {
     outline: 3px solid #b45309;
     outline-offset: 2px;
   }
   /* Anti-pattern: *:focus { outline: none; } — fails SC 2.4.7 */
   ```

3. Add a skip link if missing (first tab stop, visually hidden until focus):

   ```css
   .skip-link {
     position: absolute; left: -9999px;
   }
   .skip-link:focus {
     left: 8px; top: 8px; padding: 8px 12px;
     background: #fff; color: #1f2937; z-index: 100;
   }
   ```

4. Trap focus inside overlays (or use the native `<dialog>` element):

   ```js
   overlay.addEventListener('keydown', (e) => {
     if (e.key !== 'Tab') return;
     const f = overlay.querySelectorAll(
       'a[href],button:not([disabled]),input,select,textarea,[tabindex]:not([tabindex="-1"])');
     const first = f[0], last = f[f.length - 1];
     if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); }
     else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); }
   });
   ```

5. Screen reader pass (VO = Ctrl+Option on macOS; NVDA key = Insert):

   | Task | VoiceOver (macOS) | NVDA (Windows) |
   |------|-------------------|----------------|
   | Start/stop | Cmd+F5 | NVDA+Q |
   | Next / previous element | VO+Right / VO+Left | Down / Up |
   | Next heading | VO+Cmd+H | H |
   | Next landmark / region | VO+Cmd+J | D |
   | Elements list (headings, landmarks, links) | VO+U (rotor) | NVDA+F7 |
   | Read everything from top | VO+B | NVDA+Down |
   | Activate focused control | VO+Space | Enter |
   | Announce current focus | — | NVDA+Tab |

   Verify: headings list is meaningful; each control announces
   name + role + state ("Shipping options, collapsed, button").
6. Name/role/value check on every custom widget via DevTools > Elements >
   Accessibility pane; compare against the intended pattern. A button that
   reads "button, button" has no name; a menu that reads "list" has no role.
7. Live regions for dynamic updates — the region must exist before content
   is inserted into it:

   ```html
   <div id="cart-status" role="status" aria-live="polite">3 items in cart</div>
   ```

   Use `role="status"` (polite) for results/counts, `role="alert"`
   (assertive) only for time-critical errors. Keep announcements short.
8. Fix findings, then re-walk steps 1-6 with the mouse still away.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Focus indicator hard to see on brand color | Thicker outline + offset; do not remove outline |
| Modal built as plain div | Prefer native `<dialog>`; else trap + restore focus manually |
| Dynamic content never announced | Add `role="status"`/`aria-live` region rendered at mount |
| Widget unreadable in SR | Fix name/role/value in markup, not in the SR settings |
| Everything announces twice | Remove redundant `aria-label` duplicating visible text |
| Long page, deep menus | Verify rotor/elements-list navigation, not just linear Tab |

## Verification

- Keyboard-only walkthrough (step 1) completes with zero mouse input and
  zero invisible-focus stops; log is attached to the PR.
- VoiceOver and/or NVDA announces correct name/role/value for every widget;
  recording or transcript attached.
- Escaping any overlay returns focus to its trigger.
- Live region test: triggering a cart/error update produces one announcement.
- `rg -n "outline:\s*(none|0)" src/` returns no unmatched occurrences.

## Failure handling

- No Windows machine for NVDA: run VoiceOver and note the gap in the report;
  NVDA is free — request it before claiming coverage.
- Focus trap breaks in a framework portal: render the overlay inside the
  trigger's parent or use `FocusScope` from the component library.
- SR announces stale content: ensure the region exists at mount and you
  replace (not append) the message node.

## Limitations

- This is a smoke test by a sighted developer, not an assistive-technology
  user validation — schedule real user testing separately.
- Mobile screen readers (TalkBack, iOS VoiceOver gestures) are a separate
  pass with different commands.
- Automation cannot catch any issue in this skill; do not claim coverage
  from axe/Lighthouse alone.

## Completion criteria

- [ ] Full keyboard walkthrough passes; skip link works; no traps.
- [ ] Focus indicator visible at every stop; no bare `outline: none`.
- [ ] Modals: focus in, trap correct, Esc closes, focus restored.
- [ ] SR smoke test announces name/role/value for all custom widgets.
- [ ] Dynamic updates announced via live regions without duplication.
- [ ] Findings fixed and the walkthrough re-run clean.

## References

- ../../../references/wcag-2-2-quick-reference.md — SC 2.1.x, 2.4.x, 4.1.x.
- ../../../standards/accessibility-standards.md — repo focus/keyboard rules.

```

## Task
QA just filed six keyboard and screen reader bugs against the Account
settings area; the EM wants the blockers fixed and a repeatable retest
script, keyboard only, no mouse. Using the keyboard-screen-reader skill,
triage the bug list into findings with WCAG 2.2 success criteria, produce
copy-ready fixes (focus CSS, dialog focus management, live region, names,
tab order, skip link), and specify the retest walkthrough including the
screen reader checks — the manual pass automation cannot replace.

## Input

### File: input/bug-reports.md
```
# Sprint 41 — manual a11y bug reports (Account settings area)

Tester: Jonas K. (QA), using NVDA 2024.4 on Windows + Chrome, keyboard only
where noted. Environment: http://staging.example.com/settings

---

## BUG-311 — No visible focus anywhere in settings
Keyboard user report: "I genuinely cannot tell which control I am on."
Root cause found by dev: settings.css line 14 contains a global reset:

```css
*:focus { outline: none; }
```

No replacement indicator was added. Every button, link, and input in the
settings area is affected.

## BUG-312 — "Invite teammate" dialog breaks keyboard flow
Steps: Tab to "Invite teammate", press Enter.
Observed:
- Focus stays on the triggering button; the dialog renders visually.
- Tab moves back into the page behind the dialog; background links can be
  activated while the dialog is open.
- Esc does nothing; the only close control is an X that Tab skips over.
- After closing, focus is lost to `<body>`; the user restarts from the top
  of the page.
The dialog is a plain `<div class="modal">` rendered at the end of
`<body>`.

## BUG-313 — "Saved!" confirmation is silent in NVDA
Saving the profile shows a transient chip. NVDA announces nothing; sighted
users see the chip flash green. Dev notes: the chip is created on demand:

```js
const chip = document.createElement('div');
chip.textContent = 'Saved!';
document.querySelector('.settings-footer').append(chip);
```

No live region exists in the settings footer markup.

## BUG-314 — Preview button announces as "button, button"
The icon-only "Preview changes" control next to the profile photo announces
only "button, button" in NVDA. Markup:

```html
<button type="button" class="icon-btn preview">
  <svg viewBox="0 0 24 24" aria-hidden="true"><!-- eye icon --></svg>
</button>
```

## BUG-315 — Tab order jumps around; sticky bar hides focus
- The three "quick link" tiles carry tabindex="2", tabindex="1", and
  tabindex="3" in source order, so Tab jumps: tile 2 → tile 1 → tile 3.
- With the sticky settings toolbar open, the focused control scrolls under
  it; the focus stop is technically visible but completely covered.

## BUG-316 — No way past the 20-link legal footer by keyboard
The first Tab stop after the address bar is legal footer link #1
("Terms"), and the main settings form starts around stop 22. There is no
skip mechanism anywhere on the page.

---

Priority ask from the EM: fix the blockers first, then give QA a repeatable
retest script for the whole area, keyboard only, no mouse.

```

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

