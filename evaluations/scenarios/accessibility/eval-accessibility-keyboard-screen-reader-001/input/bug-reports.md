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
