# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: accessibility/accessible-forms
```markdown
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
   | SMS/email code | one-time-code |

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

```

## Task
The checkout payment step below is live and has open support tickets from
screen reader users who cannot pay and mobile users whose autofill never
works. Using the accessible-forms skill, list each violation with its WCAG
2.2 success criterion, produce the fully corrected form markup, and specify
the corrected error flow (per-field messages plus the submit-time error
summary) so a failed payment is recoverable without a mouse or a screen
reader workaround.

## Input

### File: input/checkout-form.html
```
<!-- Example Shop — checkout step 2: payment.
     Rendered by CheckoutForm.jsx; this is the server-rendered output.
     Known support tickets: TKT-2213 (screen reader users cannot pay),
     TKT-2198 (autofill never works on iOS). -->
<form action="/checkout/pay" method="post" novalidate>

  <h2>Payment details</h2>

  <div class="field">
    <input type="email" id="email" name="email" placeholder="you@example.com">
  </div>

  <div class="field">
    <input type="tel" id="phone" name="phone" placeholder="555-0134">
  </div>

  <div class="field">
    <label>Card number <span class="req">*</span></label>
    <input type="text" id="card" name="card" inputmode="numeric">
    <!-- on submit failure, CSS only: .field-error { border: 2px solid #c62828; }
         there is no error text element for this field -->
  </div>

  <div class="field">
    <input type="text" id="otp" name="otp" inputmode="numeric" maxlength="6">
    <p class="hint">We texted a 6-digit code to your phone.</p>
  </div>

  <h3>Billing address</h3>
  <div class="field">
    <input type="text" id="street" name="street" placeholder="Street address">
  </div>
  <div class="field">
    <input type="text" id="zip" name="zip" placeholder="Postcode">
  </div>
  <div class="field">
    <select id="country" name="country">
      <option value="">Choose…</option>
      <option value="de">Germany</option>
      <option value="nl">Netherlands</option>
    </select>
  </div>

  <h3>Delivery</h3>
  <label><input type="radio" name="delivery" value="standard"> Standard (free)</label>
  <label><input type="radio" name="delivery" value="express"> Express ($9)</label>
  <label><input type="radio" name="delivery" value="pickup"> Pickup</label>

  <p class="fineprint">Payments are processed securely by Example Pay.</p>

  <!-- JS enables this button only when every field validates;
       while disabled it offers no reason.
       NOTE: failed submits re-render with empty fields (input state lost). -->
  <button type="submit" class="btn-primary" disabled>Pay now</button>
</form>

```

## Required output
A Markdown document with exactly these three sections, in this order:

1. `## Violations` — one entry per violation with: WCAG 2.2 SC number + short
   name, the offending markup quoted, one line on who is blocked, and the
   fix.
2. `## Corrected form` — one fenced ```html block with the complete
   corrected form, double-quoted attributes: programmatic `<label for>` on
   every control, `<fieldset>`/`<legend>` around the delivery radios,
   visible required text plus the `required` attribute (an asterisk, if
   used, explained once above the form), hint text moved before its input,
   and the exact `autocomplete` values from the skill's table on every
   personal-data field (email, tel, street-address, postal-code, country,
   cc-number, one-time-code).
3. `## Error-flow behavior` — bullets specifying the corrected submit
   failure flow: per-field text messages linked with `aria-invalid="true"`
   and `aria-describedby`, an error summary (`role="alert"`,
   `tabindex="-1"`) that receives focus on failed submit with links to each
   invalid field, messages that persist until the field passes,
   re-validation on blur or submit (not per keystroke), a submit button
   that stays enabled and states what is missing, and user input preserved
   across failed submissions.

Keep the whole document under 900 words.

