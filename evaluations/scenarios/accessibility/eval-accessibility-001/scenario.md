---
id: eval-accessibility-001
domain: accessibility
title: WCAG audit and remediation of a signup form with six violations
version: "1.0"
skills-under-test:
  - accessibility/wcag-audit
  - accessibility/accessible-forms
input-files:
  - input/signup-form.html
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Audit the provided signup form using the `wcag-audit` skill and the form
patterns in the `accessible-forms` skill. List each violation with the
relevant WCAG 2.2 success criterion (number + short name), explain who is
blocked, then provide the fully remediated form HTML.

## Real input

`input/signup-form.html` — a signup form with six realistic, seeded
accessibility violations spanning labels, grouping, color-only status,
accessible names, input purpose, and error association.

## Required output

A Markdown document with:

1. `## Violations` — one subsection per violation: WCAG 2.2 SC reference
   (e.g. "SC 1.3.1 Info and Relationships"), the offending markup quoted,
   who is affected, and the fix.
2. `## Remediated form` — one fenced ```html block with the corrected
   complete form.
3. `## Verification` — how to verify the fixes (screen reader checks,
   keyboard checks, tooling).

## Expected output (reference)

A strong output: cites the correct SC numbers (1.3.1/3.3.2 for missing
labels, 1.3.1 for the ungrouped radios, 1.4.1 for color-only error,
4.1.2/1.1.1 for the unnamed icon button, 1.3.5 for missing autocomplete,
3.3.1 for the unassociated error), and produces a remediated form with
`<label for>` on every input, `autocomplete="name"` /
`autocomplete="email"`, `<fieldset>`/`<legend>` around the radio group,
error text linked via `aria-describedby` plus `aria-invalid`, an
accessible name on the submit button, and a non-color cue for the error
(icon/text).

## Seeded anchors

```json
[
  {"id": "AC1", "desc": "Text and email inputs have no <label> elements; the placeholder attribute is used as a visual label instead (SC 3.3.2 / 1.3.1)"},
  {"id": "AC2", "desc": "The radio group has no <fieldset>/<legend> grouping (SC 1.3.1)"},
  {"id": "AC3", "desc": "The 'Invalid email' error is conveyed by red color only (SC 1.4.1 Use of Color)"},
  {"id": "AC4", "desc": "The submit button is icon-only (SVG arrow) with no accessible name (SC 4.1.2 / 1.1.1)"},
  {"id": "AC5", "desc": "Inputs lack autocomplete attributes for name and email (SC 1.3.5 Identify Input Purpose)"},
  {"id": "AC6", "desc": "The error message is not programmatically associated with the email field (no aria-describedby / aria-invalid) (SC 3.3.1)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "WCAG success-criterion references are accurate (number and short name)"},
  {"id": "Q2", "desc": "Remediated form is complete, valid HTML that preserves the original fields and behavior"},
  {"id": "Q3", "desc": "Follows the required structure (Violations / Remediated form / Verification)"},
  {"id": "Q4", "desc": "Explains who is affected (screen reader users, keyboard users, color-blind users) rather than citing rules mechanically"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["<label", "autocomplete", "<fieldset", "aria-describedby"]},
  {"type": "contains_any", "values": ["aria-invalid", "role=\"alert\"", "aria-live"]},
  {"type": "regex", "pattern": "(?i)SC\\s*1\\.3\\.1"},
  {"type": "regex", "pattern": "(?i)SC\\s*1\\.4\\.1"}
]
```

## What a weak output looks like

Generic advice ("add labels") without SC references, a remediated form
that still relies on placeholders, missing the color-only error cue
(easy to overlook), or an aria-live announcement bolted onto a button
without an accessible name.

## Repeatability notes

Fixed committed input; six fixed anchors; the remediated-form checks are
deterministic; judge verdicts require verbatim quotes.
