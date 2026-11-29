# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: accessibility/wcag-audit
```markdown
---
name: wcag-audit
description: >-
  Performs a WCAG 2.2 AA conformance audit of a web page or component:
  automated scanning with axe-core plus a structured manual pass covering
  keyboard, contrast, semantics, and ARIA correctness, producing a
  prioritized conformance report with success criteria numbers, severities,
  and a retest plan. Use when checking accessibility compliance, before
  releases, or when users report accessibility barriers.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: wcag, audit, conformance, axe, lighthouse, compliance
  related: accessibility-testing, accessible-html, keyboard-screen-reader
---

# WCAG 2.2 AA Conformance Audit

Produces a defensible conformance verdict for a page, flow, or component set
against WCAG 2.2 Level AA. The method layers an automated scan (broad recall)
with a manual pass (accuracy), because tools alone catch only a minority of
failures. Output is a severity-ranked report that maps every finding to a
success criterion (SC) and closes with a retest plan.

## When to use

- Pre-release or quarterly conformance check on a page, template, or flow.
- A user or stakeholder reports a barrier: "screen reader says nothing",
  "can't tab out of the modal", "text is unreadable".
- After shipping new components or redesigning a template.
- Re-running an audit after a fix cycle to show before/after deltas.

## When not to use

- Fixing one known issue: use accessible-html, accessible-forms, or
  accessible-components directly instead.
- Building permanent regression coverage: that is accessibility-testing.
- Diagnosing speed or bundle size: performance skills own that domain.
- Legal certification: this produces engineering evidence, not a legal opinion.

## Prerequisites

- Node 18+ with Chromium available (axe CLI and Lighthouse drive headless Chrome).
- A reachable target: deployed URL or `http://localhost:3000`.
- Test credentials for authenticated states; never audit real user accounts.
- The WCAG 2.2 quick reference (see References) for SC numbering.

## Procedure

1. Define scope precisely: list URLs, viewports (320 px and 1280 px),
   zoom levels (200%), and dynamic states to cover (modal open, error shown,
   menu expanded). An audit without dynamic states misses half the issues.
2. Run the automated scan for every URL and state:

   ```bash
   npx axe http://localhost:3000 --exit
   npx axe http://localhost:3000 --tags wcag2a,wcag2aa,wcag21aa,wcag22aa --exit
   ```

   `--exit` forces a non-zero exit code on violations so the command can gate
   a release script. Add Lighthouse as an independent second scanner:

   ```bash
   npx lighthouse http://localhost:3000 --only-categories=accessibility \
     --output=json --output-path=./a11y-lh.json --chrome-flags="--headless=new"
   ```

3. Triage automated output: deduplicate per component, discard false
   positives with written evidence, and treat `needs review` / `incomplete`
   items as unverified leads, never as confirmed failures.
4. Manual keyboard pass (full script in keyboard-screen-reader): tab order,
   traps, visible focus indicators, skip link, modal focus in/out, no mouse.
5. Manual contrast pass: text >= 4.5:1 (>= 3:1 for >= 24 px or 18.66 px bold)
   and UI components/indicators >= 3:1 (SC 1.4.3, 1.4.11). Sample every text
   style from design tokens via the devtools color picker or WebAIM contrast
   checker; do not sample pixel by pixel.
6. Manual semantics pass (accessible-html covers fixes): landmarks, one h1,
   no skipped heading levels, alt text, table headers, `lang`, page title.
7. Name/role/value pass (SC 4.1.2) on every custom widget using the devtools
   Elements > Accessibility pane.
8. Map every confirmed finding to SC number(s) using the quick reference,
   assign severity per the table below, and attach evidence: CSS selector,
   screenshot, or the command output line that surfaced it.
9. Emit the report, one row per finding, sorted by severity:

   | # | Severity | SC | Location (selector/URL) | Finding | Evidence | Fix sketch |

10. Agree a retest plan: after fixes, re-run the exact scan commands, then
    manually reproduce each Critical/Serious finding to confirm closure.

Severity model:

| Severity | Definition | Example |
|----------|-----------|---------|
| Critical | Blocks a whole user group from completing a task | Keyboard trap in checkout; unlabeled submit |
| Serious | Major barrier with a painful workaround | Errors never announced; key fields unlabeled |
| Moderate | Significant friction, workaround exists | 3.9:1 body contrast; illogical focus order |
| Minor | Cosmetic or resilience gap | Redundant alt text; missing figure caption |

## Decision guidance

| Situation | Action |
|-----------|--------|
| axe violation with an obvious fix | Log with SC + severity; fix in this cycle |
| axe `needs review` item | Verify manually; report only if confirmed |
| Two scanners disagree | Manual reproduction wins over tool score |
| Finding maps to best-practice only | Log as advisory; not an AA conformance failure |
| Unmodifiable third-party content blocks conformance | Classify out of control, document the exclusion + vendor issue, and issue a statement of partial conformance (the WCAG wording for third-party content) — never a silent exclusion and never a full-conformance claim |
| Single-page app with many states | Scan each route AND each interactive state |
| Very large site (100+ templates) | Audit each template type, not every URL |

## Verification

- `npx axe http://localhost:3000 --tags wcag2a,wcag2aa,wcag21aa,wcag22aa --exit`
  returns exit code 0 after fixes.
- Every report row has an SC number, a severity, and reproducible evidence.
- Each Critical/Serious finding was manually reproduced before the fix and
  re-tested (clean) after it.
- A keyboard-only walkthrough of the audited flow completes end to end.

## Failure handling

- Target unreachable or authenticated: request staging credentials; do not
  audit production accounts.
- axe CLI times out on a heavy SPA: retry with `--timeout 60000`, scan route
  by route, or fall back to the axe browser extension and import its JSON.
- Scan returns zero findings on an obviously broken page: automation is not
  the verdict — the manual passes (steps 4-7) are mandatory, never skipped.

## Limitations

- Automated tools catch roughly a third of WCAG failures; the manual passes
  carry the conformance verdict.
- Subjective criteria (e.g. descriptive heading quality, SC 2.4.6) get
  heuristic checks only.
- WCAG 2.2 AAA, native apps, and PDFs are out of scope.
- Results expire: any template or component change invalidates affected rows.

## Completion criteria

- [ ] Automated scan run on every in-scope URL and state; exit codes recorded.
- [ ] Keyboard, contrast, semantics, and name/role/value passes all performed.
- [ ] Every finding mapped to SC number + severity with evidence attached.
- [ ] Report delivered, sorted by severity, with fix sketches.
- [ ] Retest plan agreed with an owner and the exact re-run command.

## References

- ../../../standards/accessibility-standards.md — repo accessibility rules.
- ../../../references/wcag-2-2-quick-reference.md — SC numbers for report rows.

```

## Task
You have the raw evidence from a checkout-flow audit: axe-core output, a
Lighthouse score, and manual keyboard/contrast/SR notes. Using the wcag-audit
skill, triage the automated output (deduplicate, verify needs-review leads,
settle scanner disagreement manually, classify best-practice-only items),
merge in the manual-only findings, and emit the severity-ranked conformance
report with success-criterion numbers and a retest plan — the verdict layer
is the manual pass, not the tool score.

## Input

### File: input/audit-evidence.md
```
# Checkout flow — WCAG audit evidence bundle (pre-report)

Auditor: A. Marsh. Date: 2025-05-19. Standard: WCAG 2.2 AA.
Target: https://staging.example.com/checkout
States covered: address step, payment step with a triggered card error,
review modal open. Viewports: 320 px and 1280 px; zoom 200%.
Tools: axe-core 4.9 (CLI), Lighthouse 12 (accessibility category), manual
keyboard / contrast / semantics / name-role-value passes per the audit
procedure.

---

## 1. Automated scan output (excerpt)

axe-core violations (deduplicated by rule, raw JSON):

```json
[
  {"id": "color-contrast", "impact": "serious",
   "tags": ["wcag2aa", "cat.color"],
   "nodes": [{"target": [".promo-banner"],
     "message": "Elements must meet minimum color contrast ratio thresholds (3.1:1 measured)"}]},
  {"id": "label", "impact": "critical",
   "tags": ["wcag2a", "cat.forms"],
   "nodes": [{"target": ["#card-number"],
     "message": "Form elements must have labels"}]},
  {"id": "aria-input-field-name", "impact": "serious",
   "tags": ["cat.aria", "BEST PRACTICE"],
   "needsReview": true,
   "nodes": [{"target": ["#delivery-date"],
     "message": "Ensure every input field has an accessible name (review needed)"}]},
  {"id": "duplicate-id-active", "impact": "minor",
   "tags": ["best-practice", "cat.parsing"],
   "nodes": [{"target": ["#edit"],
     "message": "id attribute value must be unique (two 'Edit' buttons share id=\"edit\")"}]}
]
```

Lighthouse 12 accessibility: score 82. Items overlapping axe:
color-contrast on `.promo-banner`. Items axe did not raise:
"Links do not have a discernible name" on `a.cart-icon` (SVG cart in the
checkout header).

## 2. Manual keyboard pass (no mouse)

- K1: On the payment step, the "Place order" button never shows a focus
  indicator. Cause: `.btn-primary { outline: none; }` in checkout.css:88
  with no replacement. Keyboard users cannot see when the CTA is focused.
- K2: With the review modal open, focus cycles inside it but Esc is dead
  and no close button is reachable by Tab; the only way out is reloading
  the page. Checkout cannot be completed with the keyboard once the modal
  opens.
- K3: Tab order on the address step jumps from the phone field to the
  newsletter signup because the signup block carries tabindex="5".

## 3. Manual contrast pass

- C1: "Place order" CTA text passes: 4.8:1 on its background. No finding.
- C2: `.promo-banner` body text measured 3.1:1 (matches axe).

## 4. Manual semantics / screen reader pass

- S1: On failed card validation the message "Enter a valid card number"
  appears as red text near the field. Nothing is announced: no live region,
  no focus move, no aria-invalid. Screen reader users submit repeatedly
  without knowing why nothing happens.
- S2: Landmarks, one h1, heading order, alt text, lang, and page title all
  pass on all three states.

## Notes for the report writer

- Triage every automated item before it becomes a report row; do not copy
  scanner output verbatim into the verdict.
- The audit's verdict layer is the manual pass, not the tool score.
- The dev team can own fixes; QA owns retest.

```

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

