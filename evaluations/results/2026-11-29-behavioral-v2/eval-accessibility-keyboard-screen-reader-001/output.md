# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:36Z_

---

## Findings

- **BUG-311**: No visible focus indicators in settings area violates WCAG 2.2 SC 2.4.7 (Focus Visible), making the interface impossible to navigate for keyboard users who cannot determine which control has focus.

- **BUG-312**: "Invite teammate" dialog breaks keyboard flow by not trapping focus (SC 2.1.2 Keyboard Operable) and failing to restore focus to the trigger element (SC 2.4.3 Focus Order), causing keyboard users to lose place in the page.

- **BUG-313**: "Saved!" confirmation lacks a live region, violating SC 4.1.3 (Status Messages) as NVDA users cannot perceive the dynamic update, creating an information gap between keyboard/mouse and screen reader users.

- **BUG-314**: Preview button lacks an accessible name, failing SC 4.1.2 (Name, Role, Value) as it announces only "button, button" instead of conveying its purpose.

- **BUG-315**: Tab order is illogical (SC 2.4.3 Focus Order) and sticky toolbar obscures focus (SC 2.4.11 Focus Not Obscured), creating barriers for keyboard users who cannot track their position or access focused content.

- **BUG-316**: No skip link to bypass repetitive content violates SC 2.4.1 Bypass Blocks, forcing keyboard users to navigate through 20+ links before reaching main content.

## Fixes

**BUG-311**: Replace global focus reset with visible focus indicators:
```css
*:focus { outline: none; }
/* Replace with: */
:focus-visible {
  outline: 3px solid #b45309;
  outline-offset: 2px;
}
```

**BUG-312**: Implement focus trap for dialog:
```js
const dialog = document.querySelector('.modal');
const trigger = document.querySelector('[data-dialog-trigger]');
dialog.addEventListener('keydown', (e) => {
  if (e.key !== 'Tab') return;
  const focusable = dialog.querySelectorAll(
    'a[href],button:not([disabled]),input,select,textarea,[tabindex]:not([tabindex="-1"])'
  );
  const first = focusable[0], last = focusable[focusable.length - 1];
  if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); }
  else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); }
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && dialog.matches(':visible')) {
    dialog.style.display = 'none';
    trigger.focus();
  }
});
```

**BUG-313**: Add persistent live region:
```html
<div id="settings-status" role="status" aria-live="polite" style="visibility: hidden;"></div>
```
```js
function showSavedMessage() {
  const status = document.getElementById('settings-status');
  status.textContent = 'Saved!';
  status.style.visibility = 'visible';
  setTimeout(() => { status.style.visibility = 'hidden'; }, 2000);
}
```

**BUG-314**: Add accessible name to preview button:
```html
<button type="button" class="icon-btn preview" aria-label="Preview changes">
  <svg viewBox="0 0 24 24" aria-hidden="true"></svg>
</button>
```

**BUG-315**: Remove custom tabindex values and adjust sticky toolbar:
```html
<!-- Remove tabindex attributes from quick link tiles -->
<div class="quick-link">Link 1</div>
<div class="quick-link">Link 2</div>
<div class="quick-link">Link 3</div>
```
```css
.settings-toolbar {
  padding-bottom: 2px; /* Ensure focused elements aren't obscured */
}
```

**BUG-316**: Add skip link as first focusable element:
```html
<a href="#main-settings" class="skip-link">Skip to main settings</a>
<main id="main-settings">
<!-- Settings content -->
</main>
```
```css
.skip-link {
  position: absolute;
  left: -9999px;
}
.skip-link:focus {
  left: 8px;
  top: 8px;
  padding: 8px 12px;
  background: #fff;
  color: #1f2937;
  z-index: 100;
}
```

## Re-test plan

**Keyboard-only walkthrough**:
1. Reload page, press Tab from address bar - first stop must be skip link, activate it, focus moves to #main-settings
2. Tab through entire page in DOM order, logging each stop - verify logical flow and no unexpected loops
3. At each stop, verify focus indicator is visible and not obscured by sticky toolbar
4. Open "Invite teammate" dialog, verify:
   - Focus moves inside dialog
   - Tab cycles only within dialog
   - Esc closes dialog and returns focus to trigger button
5. Operate all widgets with keyboard only (Enter/Space, arrows as appropriate)
6. Verify no keyboard traps exist - all overlays escapable

**Screen reader checks**:
1. Open rotor/elements list (VO+U or NVDA+F7), verify:
   - Headings list is meaningful and hierarchical
   - Landmarks/regions are properly identified
2. Focus preview button, verify announces "Preview changes, button"
3. Save profile, verify exactly one announcement of "Saved!" via live region
4. Complete walkthrough with both NVDA and VoiceOver to ensure consistent behavior
