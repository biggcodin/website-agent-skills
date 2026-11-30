---
name: accessible-forms
description: >-
  Builds accessible form controls and error flows: programmatic label
  association, fieldsets and legends, aria-describedby hints, aria-invalid
  plus the error summary pattern, required field marking, and autocomplete
  attributes for input purpose. Use when creating or fixing forms, login
  and sign-up flows, checkout inputs, or survey fields.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: forms, labels, validation, aria-invalid, autocomplete, errors
  related: accessible-html, accessible-components, wcag-audit
---

# Accessible Forms

Makes every input identifiable, understandable, and recoverable: labels are
programmatically associated, groups are named, hints ride along, errors are
announced and summarized, and personal fields declare their purpose. Covers
SC 1.3.5, 2.5.3, 3.3.1, 3.3.2, 3.3.3, 3.3.7 from WCAG 2.2 AA.

## When to use

- Creating any form: search, newsletter, login, sign-up, checkout, settings.
- axe reports "form elements must have labels" or users say errors are
  invisible after submit.
- Adding autofill, validation, or a multi-step flow.

## When not to use

- Non-form page structure: accessible-html.
- Widget-level dropdowns/comboboxes: accessible-components (and its
  references/aria-patterns.md combobox pattern).
- Whole-page conformance verdict: wcag-audit.

## Prerequisites

- Form template/component source and a running app.
- The list of personal data fields collected (drives autocomplete values).
- Node 18+ for axe; a screen reader for the final pass.

## Procedure

1. Baseline: `npx axe http://localhost:3000 --tags wcag2a,wcag2aa --exit`,
   then list every input and note which lack labels.
2. Associate labels programmatically — `for`/`id` is the default; reserve
   `aria-label` for icon-only controls and `aria-labelledby` when one visible
   element labels several inputs.

   ```html
   <label for="email">Email address</label>
   <input type="email" id="email" name="email" autocomplete="email" required
          aria-describedby="email-hint email-error">
   <p id="email-hint">We send order updates to this address.</p>
   <p id="email-error" hidden>Please enter an email like name@example.com.</p>
   ```

   Anti-patterns: placeholder as the only label (vanishes on input), labels
   that duplicate visible text via conflicting `aria-label` (breaks 2.5.3).
3. Group related controls with `<fieldset>` + `<legend>`; the legend is the
   first thing announced for each member of the group.

   ```html
   <fieldset>
     <legend>Delivery preference</legend>
     <label><input type="radio" name="delivery" value="standard"> Standard</label>
     <label><input type="radio" name="delivery" value="express"> Express</label>
   </fieldset>
   ```

4. Instructions before the input, not after: formats ("DD/MM/YYYY"),
   constraints ("8+ characters"), and which fields are required. Mark
   required with visible text plus the `required` attribute; if you use an
   asterisk, explain it once above the form.
5. Add `autocomplete` for every personal-data field (SC 1.3.5):

   | Data | autocomplete value |
   |------|--------------------|
   | Full name | name |
   | Email | email |
   | Phone | tel |
   | Street address | street-address |
   | ZIP/postcode | postal-code |
   | Country | country |
   | Card number | cc-number |
   | Password (login) | current-password |
   | Password (signup/new) | new-password |
   | SMS/email code | one-time-code |
   | Numeric/OTP keyboard | add `inputmode="numeric"` alongside `one-time-code` |

   Anti-pattern: never block paste (`onPaste` + `preventDefault`) on
   password or OTP fields — it breaks password managers and accessible
   authentication (SC 3.3.8) [flagged Critical in ui-ux-pro-max UX
   guideline data, MIT].

6. Error handling per field: on failed validation set `aria-invalid="true"`
   and point `aria-describedby` at the message id; render the message as
   text (never color or icon alone); keep it until the field passes;
   re-validate on blur or submit, not on every keystroke.
7. Error summary on submit failure: unhide the summary, move focus to it,
   and link each item to its invalid field.

   ```html
   <div id="error-summary" class="error-summary" tabindex="-1" role="alert">
     <h2>There is a problem</h2>
     <ul>
       <li><a href="#email">Enter an email address in the correct format</a></li>
       <li><a href="#postcode">Enter a valid postcode</a></li>
     </ul>
   </div>
   ```

8. Do not disable the submit button to signal an incomplete form; if it is
   disabled, state what is missing. Preserve user input across failed
   submissions and never ask again for data already given (SC 3.3.7).
9. Verify: axe exits 0; screen reader announces label + hint + error for a
   deliberately failed submit; keyboard-only submit works end to end.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Single visible label | `for`/`id` association |
| Icon-only search button | `aria-label` matching visible purpose |
| One heading labels a group of inputs | `aria-labelledby="#heading-id"` |
| Client-side instant validation | Validate on blur; announce via describedby, not toast |
| Error shown only as red border | Illegal: text message required (SC 1.4.1, 3.3.1) |
| Optional fields | Label says "optional"; do not mark required ones with only `*` |
| OTP code input | `autocomplete="one-time-code"` for SMS codes |

## Verification

- `npx axe http://localhost:3000 --tags wcag2a,wcag2aa --exit` exits 0.
- Every input has a programmatic label (check the Accessibility pane name).
- Failed submit: focus lands on the error summary; each link jumps to its
  field; the field announces its error via `aria-describedby`.
- Personal fields carry the correct `autocomplete` values (grep the form).
- Required fields are marked with text, not color alone.

## Failure handling

- Third-party field component that blocks label association: wrap it and
  associate via `aria-labelledby`, or open an upstream issue — do not ship
  an unlabeled input.
- Framework re-renders erase `aria-invalid`: keep error state in the form
  state model so it survives renders.
- Error summary not announced by VoiceOver: keep `role="alert"` on a node
  that exists before insert, and move focus manually as the fallback.

## Limitations

- Does not cover custom select/combobox widgets (see accessible-components).
- Autocomplete improves autofill and cognition (SC 1.3.5) but is not
  authentication security guidance.
- Multi-page form state (SC 3.3.7 redundant entry) needs app-level design,
  not just markup.

## Completion criteria

- [ ] Every control labeled; groups have fieldset/legend; hints before inputs.
- [ ] Required marked with text + `required`; asterisks explained if used.
- [ ] `autocomplete` present on all personal-data fields.
- [ ] Per-field errors: `aria-invalid` + describedby message, text not color.
- [ ] Error summary pattern works: focused on submit, links jump to fields.
- [ ] axe exits 0 and SR submit pass recorded.

## References

- ../../../references/wcag-2-2-quick-reference.md — SC 1.3.5, 3.3.1-3.3.8.
- ../../../standards/accessibility-standards.md — repo form rules.
