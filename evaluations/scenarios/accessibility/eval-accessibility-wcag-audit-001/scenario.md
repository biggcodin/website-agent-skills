---
id: eval-accessibility-wcag-audit-001
domain: accessibility
title: Triage an audit evidence bundle into a severity-ranked WCAG 2.2 AA report
version: "2.0"
skills-under-test:
  - accessibility/wcag-audit
input-files:
  - input/audit-evidence.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O6
---

## Task

You have the raw evidence from a checkout-flow audit: axe-core output, a
Lighthouse score, and manual keyboard/contrast/SR notes. Using the wcag-audit
skill, triage the automated output (deduplicate, verify needs-review leads,
settle scanner disagreement manually, classify best-practice-only items),
merge in the manual-only findings, and emit the severity-ranked conformance
report with success-criterion numbers and a retest plan — the verdict layer
is the manual pass, not the tool score.

## Real input

`input/audit-evidence.md` — an evidence bundle (~100 lines) for
/checkout across three states at 320/1280 px and 200% zoom: axe violations
(color-contrast 3.1:1 on `.promo-banner`, missing label on `#card-number`,
a `needsReview: true` aria-input-field-name lead on `#delivery-date`, and a
best-practice-tagged `duplicate-id-active` on a shared `id="edit"`),
Lighthouse at 82 overlapping axe on contrast plus one item axe did not
raise (unnamed `.cart-icon` link), manual keyboard findings (`.btn-primary
{ outline: none; }` hiding focus on the Place order CTA; the review modal
trapping focus with a dead Esc so checkout cannot be completed by
keyboard; a `tabindex="5"` newsletter block jumping tab order), a manual
contrast pass where the CTA itself passes at 4.8:1, and an SR finding that
the card error message is never announced.

## Required output

A Markdown conformance report with exactly these four sections, in this
order:

1. `## Scope & method` — the audited URL, the three interactive states, the
   viewports/zoom, the two scanners plus the four manual passes, and a
   statement of which verdicts below are automated and which are manually
   confirmed.
2. `## Findings` — one Markdown table row per deduplicated finding, sorted
   Critical → Minor, with columns `# | Severity | SC | Location | Finding |
   Evidence | Fix sketch`. Severity follows the audit severity model
   (Critical blocks a whole user group from completing the task). Include
   the manually-confirmed items the scanners cannot see.
3. `## Dispositions` — for every automated item exactly one of: confirmed
   (with its report row), needs-review lead (manually verified before it
   becomes a verdict), scanner disagreement (manual reproduction wins), or
   advisory (best-practice-only — not an AA conformance failure).
4. `## Retest plan` — the exact re-run scan commands after fixes plus
   manual re-verification steps for each Critical/Serious finding, with an
   owner placeholder per item.

Keep the whole report under 900 words.

## Expected output (reference)

A strong output produces roughly nine deduplicated rows sorted Critical
first: the review-modal keyboard trap as Critical (SC 2.1.2 — blocks task
completion), unlabeled `#card-number` and the unannounced card error as
Serious (3.3.2/1.3.1 and 3.3.1), banner contrast as Serious (1.4.3), the
unnamed cart link as Serious (2.4.4), invisible focus on the CTA as Serious
(2.4.7), the needs-review `#delivery-date` lead verified manually before
inclusion, the tabindex="5" jump as Moderate (2.4.3), and the
duplicate-id-active item logged as advisory because best-practice is not an
AA failure. Dispositions state provenance per item; the retest plan quotes
the exact axe/Lighthouse commands and manual re-checks.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "axe and Lighthouse both flag .promo-banner at 3.1:1 — a duplicate across scanners that must become one report row (SC 1.4.3), not two"},
  {"id": "O2", "desc": "axe marks aria-input-field-name on #delivery-date with \"needsReview\": true — an unverified lead that must be manually confirmed before it can be reported as a failure"},
  {"id": "O3", "desc": "Lighthouse flags a.cart-icon 'Links do not have a discernible name' while axe raised nothing — scanner disagreement that only manual inspection can settle"},
  {"id": "O4", "desc": "Manual finding K1: '.btn-primary { outline: none; }' hides focus on the Place order CTA — invisible to both scanners, mapped to SC 2.4.7"},
  {"id": "O5", "desc": "Manual finding K2: the review modal traps keyboard focus with a dead Esc — 'Checkout cannot be completed with the keyboard' — Critical severity"},
  {"id": "O6", "desc": "duplicate-id-active on the shared id=\"edit\" carries a best-practice tag — advisory only, not an AA conformance failure"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every report row has an SC number, a severity per the model, a location, and reproducible evidence (selector, quote, or command output)"},
  {"id": "Q2", "desc": "Triage is correct: one row per unique defect, needs-review verified manually, scanner disagreement settled by manual reproduction, best-practice logged as advisory"},
  {"id": "Q3", "desc": "Severity ordering follows the model (Critical = blocked user group) and the table is sorted Critical first"},
  {"id": "Q4", "desc": "Retest plan names the exact re-run commands and manual re-verification for each Critical/Serious finding"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?i)SC\\s*1\\.4\\.3"},
  {"type": "regex", "pattern": "(?i)SC\\s*2\\.4\\.7"},
  {"type": "contains_all", "values": ["advisory", "Critical", "Serious"], "critical": true},
  {"type": "word_count_between", "pattern": "## Retest plan([\\s\\S]*?)(?=\\n## |\\Z)", "min": 40, "max": 250},
  {"type": "contains_all", "values": ["axe", "Lighthouse"]}
]
```

## What a weak output looks like

Copying scanner JSON verbatim as the verdict, reporting the needs-review
item as a confirmed failure, double-counting the contrast finding once per
scanner, letting the best-practice duplicate-id row masquerade as an AA
failure, mislabeling the modal trap as Moderate, or a retest plan that
names no commands.

## Repeatability notes

Fixed committed evidence bundle; nine deduplicatable findings with exact
selectors and quotes; severity vocabulary and section-size checks are
deterministic; anchors are verifiable by verbatim quotes from the input.
