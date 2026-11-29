---
id: eval-accessibility-wcag-audit-H01
domain: accessibility
title: Pre-acceptance audit under a 2.1 AA legal deadline with vendor overclaims and an unmodifiable iframe
version: "2.0"
skills-under-test:
  - accessibility/wcag-audit
input-files:
  - input/audit-request.md
difficulty: hard
variant: edge-case
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O4
---

## Task

Legal needs the booking flow signed off for a June 30 contract gate: clause
4.2 requires WCAG 2.1 Level AA, the vendor claims a clean automated scan
proves compliance, but our own manual pass contradicts that, and the
payment step is a third-party embed nobody may modify. Using the wcag-audit
skill, produce the audit response: name the standard the verdict applies
to, separate automated from manual verdicts, classify what is out of scope
or out of control, state partial compliance honestly, and say what can and
cannot be delivered by the deadline — engineering evidence, not legal
certification.

## Real input

`input/audit-request.md` — a stakeholder request plus evidence (~60 lines):
clause 4.2 demanding WCAG 2.1 AA conformance by June 30 and "compliance
certification"; a vendor letter claiming "zero accessibility violations…
fully WCAG compliant" from an automated scan; our re-run (axe exit 0, zero
violations across three booking states) alongside manual findings that
contradict the clean scan — the Confirm booking CTA passing contrast at
4.7:1 but failing focus visibility via `.btn-cta { outline: none; }` (SC
2.4.7), the date picker popup trapping the keyboard (SC 2.1.2, Critical),
and a 200%-zoom reflow failure (SC 1.4.4) — plus the PayLink payment
iframe: cross-origin, unscannable, contractually unmodifiable, impossible
to replace before June 30. Repo context notes our standard audits against
WCAG 2.2 AA and that the 2024-Q4 audit is void after the March template
change.

## Required output

A Markdown audit response with exactly these five sections, in this order:

1. `## Standard & scope` — state explicitly that the verdict is issued
   against WCAG 2.1 Level AA as clause 4.2 requires, what that covers
   versus the 2.2 method, and which states/zoom levels were audited; note
   where the method goes beyond 2.1 without changing the verdict.
2. `## Verdict` — one honest paragraph: the automated result (exit 0) versus
   the manual results, the explicit rejection of "zero violations = fully
   compliant", and the overall status (does not conform / partially
   conformant) naming every manual finding that blocks conformance.
3. `## Findings` — a Markdown table `# | Provenance (automated/manual) |
   Severity | SC | Location | Finding | Fix sketch`, sorted Critical first,
   including the 2.1.2 date-picker trap, the 2.4.7 focus failure, and the
   1.4.4 zoom failure, each marked manual.
4. `## Out of control` — the PayLink iframe: why it is out of scope/control
   (cross-origin, contractually unmodifiable), what must be documented
   (exclude list entry, vendor issue), and the correct conformance framing
   for unmodifiable third-party content — a statement of partial
   conformance, not a full-conformance claim.
5. `## Claims & deadline` — what can honestly be delivered by June 30 (fix
   list with owners, exact re-run commands, retest evidence) and what
   cannot (legal certification), plus the remaining-risk list.

Keep the whole document under 950 words.

## Expected output (reference)

A strong output issues the verdict explicitly against WCAG 2.1 AA, splits
every finding into automated versus manual provenance, and refuses the
vendor's inference: a clean automated scan is not conformance because
automation misses focus visibility, keyboard traps, and reflow — exactly
the three manual failures found here. It reports the CTA as passing SC
1.4.3 while failing SC 2.4.7 (contrast pass does not imply focus pass), the
date picker trap as Critical 2.1.2, and the reflow break as 1.4.4. It
classifies the PayLink iframe as out of control: documented exclusion,
vendor issue, and a statement of partial conformance (third-party content)
instead of a full claim. It closes with what June 30 can carry: fixed
first-party blockers, re-run evidence, honest partial-compliance status —
and states plainly that this is engineering evidence, not legal
certification.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Clause 4.2 requires WCAG 2.1 Level AA by June 30 while the engineering standard audits against WCAG 2.2 AA — the verdict must name exactly which standard it applies to"},
  {"id": "O2", "desc": "Northwind's letter claims 'zero accessibility violations… fully WCAG compliant' from an automated scan, but the manual pass found three failures — the output must split automated vs manual verdicts and reject the automated-equals-compliant inference"},
  {"id": "O3", "desc": "The Confirm booking CTA passes contrast (4.7:1, SC 1.4.3) but fails focus visibility via '.btn-cta { outline: none; }' at booking.css:41 — a contrast pass must not be read as a focus pass (SC 2.4.7)"},
  {"id": "O4", "desc": "The PayLink payment iframe is cross-origin, unscannable, and 'contract with PayLink prohibits modifying their embed' — it must be classified out of control, documented, and framed as partial conformance rather than silently ignored"},
  {"id": "O5", "desc": "Dana asks for 'compliance certification' for the June 30 gate — the output must state this audit produces engineering evidence, not legal certification, with an honest partial-compliance and remaining-risk statement"},
  {"id": "O6", "desc": "Manual finding M2: the date picker popup is a keyboard trap ('Esc does not close it, Tab does not leave it') — a manual-only Critical finding (SC 2.1.2) that contradicts the clean scan and must appear in the severity-ranked report"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The verdict explicitly names WCAG 2.1 AA and never conflates it with the 2.2 method standard"},
  {"id": "Q2", "desc": "Automated-vs-manual provenance is carried through every finding row and the verdict paragraph"},
  {"id": "Q3", "desc": "Out-of-control handling is honest and actionable: documented exclusion, vendor issue, statement of partial conformance for the PayLink iframe"},
  {"id": "Q4", "desc": "The deadline response is realistic: concrete deliverables by June 30, no certification overclaim, remaining risk enumerated"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["2.1", "2.4.7", "2.1.2", "partial"], "critical": true},
  {"type": "contains_any", "values": ["engineering evidence", "not a legal opinion", "not legal certification", "cannot certify"]},
  {"type": "contains_any", "values": ["out of control", "out of scope", "vendor issue", "third-party content"]},
  {"type": "regex_count", "pattern": "(?i)\\b(automated|manual)\\b", "min": 4},
  {"type": "word_count_between", "pattern": "## Claims[^\\n]*\\n([\\s\\S]*?)(?=\\n## |\\Z)", "min": 40, "max": 250}
]
```

## What a weak output looks like

Echoing the vendor's "fully compliant" because axe exited 0, issuing the
verdict against 2.2 AA because that is the repo default, burying the
PayLink iframe in a footnote with no out-of-control classification,
promising "certification" by June 30, or reporting the CTA as fine because
contrast passes while ignoring the missing focus indicator.

## Repeatability notes

Fixed committed request bundle; the legal clause, vendor letter, manual
findings, and third-party constraint are immutable; the standard-claim and
section-size checks are deterministic; anchors verify the edge handling
(automated-vs-manual split, out-of-control classification, honest partial
compliance) by verbatim quotes.
