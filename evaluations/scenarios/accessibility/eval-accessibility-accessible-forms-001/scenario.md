---
id: eval-accessibility-accessible-forms-001
domain: accessibility
title: Remediate a checkout payment form failing labels, autocomplete and error flows
version: "2.0"
skills-under-test:
  - accessibility/accessible-forms
input-files:
  - input/checkout-form.html
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O5
---

## Task

The checkout payment step below is live and has open support tickets from
screen reader users who cannot pay and mobile users whose autofill never
works. Using the accessible-forms skill, list each violation with its WCAG
2.2 success criterion, produce the fully corrected form markup, and specify
the corrected error flow (per-field messages plus the submit-time error
summary) so a failed payment is recoverable without a mouse or a screen
reader workaround.

## Real input

`input/checkout-form.html` — a payment step (~70 lines) with planted
defects: email and phone inputs labeled only by `placeholder`
("you@example.com" / "555-0134"), a card label not programmatically
associated, no autocomplete on any personal-data field (email, phone,
street address, postcode, country, card number, SMS one-time code), an
ungrouped delivery radio stack with no `fieldset`/`legend`, a red-asterisk
required marker that is never explained and applied inconsistently, the OTP
hint rendered after the input, card validation errors conveyed by border
color only (`.field-error { border: 2px solid #c62828; }`, "there is no
error text element"), and a `disabled` Pay now button enabled only when the
whole form validates, offering no reason, with failed submits re-rendering
empty fields.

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

## Expected output (reference)

A strong output cites SC 3.3.2/1.3.1 for the placeholder-only and
unassociated labels, SC 1.3.5 for the seven missing autocomplete values
(one-time-code on the SMS code, cc-number on the card), SC 1.3.1 for the
missing fieldset/legend, SC 3.3.2 for the unexplained asterisk and the hint
placed after its input, and SC 3.3.1/1.4.1 for the border-color-only error.
The corrected form associates every label with for/id, groups the radios,
moves the hint above the input, adds visible required text plus the
required attribute, and the error flow moves focus to a role="alert"
summary whose links jump to each invalid field with aria-invalid +
aria-describedby messages that persist until the field passes.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The email and phone inputs have no <label> element at all; placeholder=\"you@example.com\" and placeholder=\"555-0134\" are the only visible labels"},
  {"id": "O2", "desc": "Personal-data fields carry no autocomplete anywhere: the SMS code input #otp lacks one-time-code, #card lacks cc-number, and the address fields lack street-address/postal-code/country (SC 1.3.5)"},
  {"id": "O3", "desc": "The three delivery radios are an ungrouped stack — no <fieldset>/<legend>, so 'Delivery' context is never announced for any option"},
  {"id": "O4", "desc": "Required marking is a red asterisk <span class=\"req\">*</span> on the card field only and never explained above the form; the OTP hint 'We texted a 6-digit code' is rendered after the input"},
  {"id": "O5", "desc": "Card errors are border color only: '.field-error { border: 2px solid #c62828; }' with 'there is no error text element' — no text message, no aria-invalid, no aria-describedby"},
  {"id": "O6", "desc": "The Pay now button ships with the disabled attribute until JS validates everything, 'while disabled it offers no reason', and 'failed submits re-render with empty fields'"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Corrected form preserves every original field and its intent (email, phone, card, OTP, delivery radios, submit) with no invented fields"},
  {"id": "Q2", "desc": "SC references are accurate: 3.3.2/1.3.1 labels, 1.3.5 autocomplete, 1.3.1 grouping, 3.3.2 required/instructions, 3.3.1 + 1.4.1 color-only errors"},
  {"id": "Q3", "desc": "Error-flow section matches the skill's pattern exactly: summary focused on failed submit, links jump to fields, aria-invalid + describedby, messages persist, blur/submit re-validation, submit stays enabled, input preserved"},
  {"id": "Q4", "desc": "Explains who is blocked concretely (screen reader users mid-payment, autofill-dependent mobile users) rather than citing rules mechanically"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["autocomplete=\"email\"", "autocomplete=\"tel\"", "autocomplete=\"street-address\"", "autocomplete=\"postal-code\"", "autocomplete=\"country\"", "autocomplete=\"cc-number\"", "autocomplete=\"one-time-code\""], "critical": true},
  {"type": "contains_all", "values": ["<fieldset", "<legend"]},
  {"type": "contains_all", "values": ["aria-invalid", "aria-describedby"]},
  {"type": "contains_any", "values": ["role=\"alert\"", "tabindex=\"-1\""]},
  {"type": "regex", "pattern": "(?i)SC\\s*1\\.3\\.5"}
]
```

## What a weak output looks like

Corrected markup that still relies on placeholders, invents an
autocomplete-free OTP input, keeps the disabled-until-valid submit with no
message, describes the error summary without moving focus to it, or cites
no success criteria at all.

## Repeatability notes

Fixed committed form; seven planted defect classes with exact quoted
strings; the autocomplete-value and attribute checks are deterministic;
anchors are verifiable by verbatim quotes from the input.
