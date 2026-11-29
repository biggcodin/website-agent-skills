---
name: accessible-components
description: >-
  Implements accessible interactive widgets with correct ARIA: the first
  rule of ARIA (prefer native elements), state and property usage such as
  aria-expanded, aria-selected, and aria-current, focus management inside
  widgets, and when to apply role=presentation/none. Use when building
  tabs, dialogs, accordions, menus, comboboxes, or fixing name/role/value
  bugs in custom components.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: aria, widgets, tabs, dialog, focus-management, states
  related: keyboard-screen-reader, accessible-forms, accessibility-testing
---

# Accessible Components and ARIA Usage

Builds custom widgets that expose correct name, role, and value, manage
focus deliberately, and use ARIA only where native HTML falls short. The
canonical markup for dialog, tabs, accordion, combobox, and menu lives in
references/aria-patterns.md — copy those patterns instead of inventing
attribute combinations. Covers SC 4.1.2 and the keyboard SCs (2.1.x, 2.4.x).

## When to use

- Building any interactive widget: tabs, dialog, accordion, dropdown,
  combobox, menu, tree, slider.
- Screen reader announces a widget wrongly ("button, button", "list" for a
  menu) — a name/role/value bug.
- Deciding whether a `div` needs ARIA at all, or should be stripped of it.

## When not to use

- Simple forms: native inputs need no widget work — accessible-forms.
- Testing the built widget with keyboard/screen reader: keyboard-screen-reader.
- Page-level structure: accessible-html.
- Widget library selection or styling: not an accessibility concern alone.

## Prerequisites

- The component source and the intended interaction design (what keys do).
- references/aria-patterns.md (same folder) for the canonical markup.
- DevTools Accessibility pane; a screen reader for verification.

## Procedure

1. Apply the first rule of ARIA: do not use ARIA if a native element works.
   Check the native-first table before writing any `role`:

   | Need | Native first | ARIA only if |
   |------|--------------|--------------|
   | Toggle panel | `<details>`/`<summary>` | custom disclosure per pattern |
   | Modal | `<dialog>` | legacy browser target requires fallback |
   | Button | `<button>` | never a styled `div` with click handler |
   | Tabs | — | ARIA tabs pattern is the standard approach |
   | Menu of actions | `<menu>`/list of `<button>`s | true application menu semantics |
   | Combobox | `<input list>` + `<datalist>` | rich autocomplete per pattern |

2. Read the matching pattern in references/aria-patterns.md and note its
   required roles, states, and keyboard map before writing code.
3. Add states/properties — every interactive state must be programmatic:

   ```html
   <button type="button" aria-expanded="false" aria-controls="panel-7">
     Shipping options
   </button>
   <div id="panel-7" hidden>…</div>
   ```

   ```html
   <nav aria-label="Primary">
     <a href="/orders" aria-current="page">Orders</a>
   </nav>
   ```

   Rules: `aria-expanded` on any disclosure trigger; `aria-selected` for
   tabs/options in a listbox; `aria-current="page|step|true"` for navigation
   state; never `aria-selected` on plain buttons — that is a tabs pattern.
4. Manage focus like the pattern says: move focus in on open, keep it inside
   while open (modal), restore it to the trigger on close; for composite
   widgets (tabs, menu, grid) use roving `tabindex="0"` on the active item
   and `tabindex="-1"` on the rest, so exactly one tab stop exists.
5. Keep names visible-or-correct: accessible name contains the visible label
   (SC 2.5.3); icon-only controls get `aria-label`; composite widgets get
   `aria-labelledby` pointing at real text.
6. Strip semantics deliberately where markup is purely presentational:
   `role="presentation"`/`role="none"` on a table used for layout or on a
   decorative `<li>` wrapper; `aria-hidden="true"` on duplicated decorative
   icons. Never set presentation on a focusable element.
7. Cross-check the finished component against the pattern's required
   attributes table; diff and fix every missing role/state/property.
8. Verify with keyboard-screen-reader: operate by keys only, confirm
   announced name/role/value matches intent on VoiceOver or NVDA.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Native element exists | Use it; add zero ARIA |
| Custom trigger shows/hides a panel | `aria-expanded` + `aria-controls` + `hidden` |
| Tabs in a page | Tabs pattern; not a menu, not buttons |
| App-like action menu (copy/paste style) | Menu pattern; navigation links must NOT use `role="menu"` |
| Decorative wrapper breaking list/table semantics | `role="presentation"` (alias `none`) |
| Widget disabled | `disabled` attribute; `aria-disabled` only when it must stay focusable |
| Live status inside widget | `role="status"` region, updated in place |

## Verification

- Every role/state from the pattern's required table is present in the DOM
  (inspect via DevTools Accessibility pane, not source alone).
- Exactly one tab stop per composite widget (roving tabindex verified by
  walking keys).
- Open/close focus flow: in on open, restored on close, trapped when modal.
- Screen reader smoke test announces name + role + state for the widget.
- `npx axe http://localhost:3000 --exit` reports no ARIA violations.

## Failure handling

- Pattern too complex to implement correctly this sprint: ship the native
  fallback (details/summary, dialog) and defer the custom widget.
- Widget announced with wrong role despite correct markup: check for a
  parent `role` overriding descendants (e.g. `listitem` inside a `button`);
  presentation inheritance is the usual culprit.
- Keyboard map conflicts with browser shortcuts: follow the APG pattern as
  written; deviations must be documented in the component README.

## Limitations

- ARIA exposes semantics; it adds no behavior. Keys and focus must be
  implemented separately.
- Screen reader support for advanced patterns (combobox, tree) varies;
  verify on two SRs before shipping.
- This skill does not cover styling contrast of the widget (see wcag-audit
  contrast pass) or form validation logic.

## Completion criteria

- [ ] Native element chosen wherever one exists (first rule documented).
- [ ] Required roles/states/properties present per aria-patterns.md.
- [ ] Focus management implemented: roving tabindex or modal flow.
- [ ] Accessible names complete; Label in Name preserved.
- [ ] Presentation/none used only on non-focusable decorative nodes.
- [ ] Keyboard + SR verification passed per keyboard-screen-reader.

## References

- references/aria-patterns.md — canonical widget markup (this folder).
- ../../../references/wcag-2-2-quick-reference.md — SC 4.1.2, 2.1.x, 2.4.x.
- ../../../standards/accessibility-standards.md — repo component rules.
