# Canonical ARIA Widget Patterns

Companion reference for accessible-components. Source of truth:
https://www.w3.org/WAI/ARIA/apg/ — verify before shipping a new pattern.
Rule zero: prefer native elements (`button`, `details/summary`, `dialog`,
`datalist`). Use these patterns only when native cannot do the job, and copy
the required attributes exactly — partial ARIA is worse than none.

Every pattern below lists: required roles, required name/role/value
attributes, the keyboard contract, and a minimal markup skeleton.

---

## 1. Dialog (modal)

When: content that requires user action and blocks the rest of the page.

Required roles/attributes:

| Attribute | On | Requirement |
|-----------|----|-------------|
| `role="dialog"` | container | required (native `<dialog>` sets it) |
| `aria-modal="true"` | container | required when background is inert |
| `aria-labelledby="#title-id"` | container | required name — visible dialog title |
| `aria-describedby="#desc-id"` | container | optional but recommended |

Keyboard contract: `Tab`/`Shift+Tab` cycle inside the dialog only; `Esc`
closes; focus moves to the first focusable element (or the dialog itself) on
open; focus returns to the trigger on close. Background content gets
`inert`/`aria-hidden` while open.

```html
<div role="dialog" aria-modal="true" aria-labelledby="dlg-t" aria-describedby="dlg-d">
  <h2 id="dlg-t">Delete order?</h2>
  <p id="dlg-d">This cannot be undone.</p>
  <button type="button">Cancel</button>
  <button type="button">Delete</button>
</div>
```

Pitfalls: no accessible name; focus allowed to escape to the page behind;
no focus restoration on close.

---

## 2. Tabs

When: panels that swap in place, where users may want all content on one
page printed/prefetched — otherwise prefer plain headings.

Required roles/attributes:

| Attribute | On | Requirement |
|-----------|----|-------------|
| `role="tablist"` | wrapper | required; add `aria-label` naming the tab set |
| `role="tab"` | each trigger | required |
| `aria-selected="true|false"` | each tab | required state |
| `aria-controls="#panel-id"` | each tab | required |
| `tabindex="0"` on active tab, `-1` on others | roving | required |
| `role="tabpanel"` + `aria-labelledby="#tab-id"` | each panel | required |
| `aria-orientation="vertical"` | tablist | only when vertical |

Keyboard contract: `Left`/`Right` (or `Up`/`Down` when vertical) move focus
and selection; `Home`/`End` jump; `Delete`-style removal keys per APG if
tabs are closable. Selection follows focus (automatic activation) unless the
panels are heavy — then `Enter`/`Space` activates (manual activation).

```html
<div role="tablist" aria-label="Account settings">
  <button role="tab" id="tab-profile" aria-selected="true"
          aria-controls="panel-profile">Profile</button>
  <button role="tab" id="tab-billing" aria-selected="false" tabindex="-1"
          aria-controls="panel-billing">Billing</button>
</div>
<div role="tabpanel" id="panel-profile" aria-labelledby="tab-profile">…</div>
```

Pitfalls: `aria-selected` on non-tab buttons; all tabs in the tab order
(should be roving); panels without names.

---

## 3. Accordion / Disclosure

When: collapsible sections of static content. Prefer native
`<details>`/`<summary>`; use the ARIA pattern when styling forces a button.

Required attributes:

| Attribute | On | Requirement |
|-----------|----|-------------|
| `aria-expanded` | trigger button | required, `true`/`false` |
| `aria-controls="#panel-id"` | trigger button | recommended |
| `role="region"` + `aria-labelledby="#trigger-id"` | panel | recommended |

Keyboard contract: `Enter`/`Space` toggle; `Tab` reaches each header;
optional `Up`/`Down`/`Home`/`End` navigation between headers in large sets.

```html
<h3><button type="button" id="acc-1-h" aria-expanded="false" aria-controls="acc-1">
  Returns policy
</button></h3>
<div id="acc-1" role="region" aria-labelledby="acc-1-h" hidden>…</div>
```

Pitfalls: panel hidden with CSS `display:none` while `aria-expanded` stays
true; trigger is a `div` instead of a button; nested interactive elements.

---

## 4. Combobox (input + popup listbox)

When: a text input that offers filtered options, autocomplete, or a picker.

Required roles/attributes:

| Attribute | On | Requirement |
|-----------|----|-------------|
| `role="combobox"` | input | required (native `<input list>` handles simple cases) |
| `aria-expanded` | input | required |
| `aria-controls="#listbox-id"` | input | required when popup open |
| `aria-autocomplete="list|both"` | input | required when filtering |
| `aria-activedescendant="#option-id"` | input | required for focus-follows-highlight |
| `role="listbox"` | popup | required |
| `role="option"` + `aria-selected` | each option | required |
| `aria-labelledby`/`aria-label` | input | required name |

Keyboard contract: `Down`/`Up` move the active option (`aria-activedescendant`
stays on the input); `Enter` selects; `Esc` closes and reverts; `Tab`
accepts and leaves; `Home`/`End`/typeahead inside the listbox.

```html
<label for="city">City</label>
<input id="city" role="combobox" aria-expanded="false"
       aria-controls="city-list" aria-autocomplete="list">
<ul id="city-list" role="listbox" hidden>
  <li role="option" id="opt-1" aria-selected="false">Amsterdam</li>
</ul>
```

Pitfalls: highlight moves real DOM focus instead of `aria-activedescendant`
(then options must get `tabindex="-1"` management); popup rendered but not
linked via `aria-controls`; no way to dismiss with `Esc`.

---

## 5. Menu (application menu button)

When: app-style action lists (undo, copy, settings) opened from a button.
Do NOT use for site navigation — screen reader users expect app-menu
keyboard behavior; nav links belong in a plain list.

Required roles/attributes:

| Attribute | On | Requirement |
|-----------|----|-------------|
| `aria-haspopup="true"` (or `"menu"`) | trigger button | required |
| `aria-expanded` | trigger button | required |
| `aria-controls="#menu-id"` | trigger button | recommended |
| `role="menu"` | popup | required |
| `role="menuitem"` (or `menuitemcheckbox`/`radio`) | each item | required |
| `aria-label` on menu | menu | required when items are icon-only |

Keyboard contract: `Down`/`Up` cycle items; `Right` opens a submenu, `Left`
closes; `Enter`/`Space` activate; `Esc` closes the menu and returns focus to
the trigger; `Tab` closes the menu and leaves it; first item receives focus
on open.

```html
<button type="button" aria-haspopup="menu" aria-expanded="false"
        aria-controls="doc-menu">Document actions</button>
<ul id="doc-menu" role="menu" hidden>
  <li role="none"><button type="button" role="menuitem">Duplicate</button></li>
  <li role="none"><button type="button" role="menuitem">Archive</button></li>
</ul>
```

Pitfalls: `role="menu"` on navigation bars (wrong pattern — use a nav list);
focus left inside a closed menu; missing `aria-haspopup` so SR users do not
expect arrow-key behavior.

---

## Focus management summary

| Widget | On open | While open | On close |
|--------|---------|------------|----------|
| Dialog | first focusable / dialog | trapped (`Tab` cycles) | restore to trigger |
| Tabs | active tab (`tabindex=0`) | arrows move focus | n/a (always open) |
| Accordion | trigger keeps focus | n/a | n/a |
| Combobox | input keeps focus | `aria-activedescendant` | focus on input |
| Menu | first menuitem | arrows cycle, `Tab` exits | restore to trigger |

## Common mistakes checklist

- [ ] Accessible name missing (icon-only control, unlabeled dialog).
- [ ] State not programmatic (`aria-expanded`/`aria-selected` absent).
- [ ] All items in the tab order instead of roving tabindex / arrows.
- [ ] `role="menu"` used for navigation links.
- [ ] Focusable element given `role="presentation"` (silently removes it).
- [ ] Panel hidden visually but still exposed, or vice versa.
- [ ] Esc does nothing; focus never restored to the trigger.
