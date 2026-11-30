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
   | Next landmark / region | VO+U (rotor, choose Landmarks) | D |
   | Elements list (headings, landmarks, links) | VO+U (rotor) | NVDA+F7 |
   | Read everything from top | VO+A | NVDA+Down |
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
