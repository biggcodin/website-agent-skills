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
Legal needs the booking flow signed off for a June 30 contract gate: clause
4.2 requires WCAG 2.1 Level AA, the vendor claims a clean automated scan
proves compliance, but our own manual pass contradicts that, and the
payment step is a third-party embed nobody may modify. Using the wcag-audit
skill, produce the audit response: name the standard the verdict applies
to, separate automated from manual verdicts, classify what is out of scope
or out of control, state partial compliance honestly, and say what can and
cannot be delivered by the deadline — engineering evidence, not legal
certification.

## Input

### File: input/audit-request.md
```
# Booking flow — pre-acceptance audit request (URGENT)

From: Dana Reyes, Program Manager, PublicSector EU contract
To: Web Platform team
Date: 2025-05-26

Team — the contract acceptance gate is June 30. Legal clause 4.2 requires
the booking flow to conform to **WCAG 2.1 Level AA**. The vendor who built
the flow (Northwind Digital) sent us this letter last week:

> "Our automated scan of the booking flow returned zero accessibility
> violations. We therefore confirm the implementation is fully WCAG
> compliant and ready for acceptance."

Dana asks us to deliver "compliance certification" for the June 30 gate.

## What we actually re-ran (2025-05-25, staging)

### Automated
axe-core 4.9, tags wcag2a,wcag2aa,wcag21aa, exit code 0, zero violations,
across all three booking states (search, passenger details, confirm).

### Manual keyboard pass (finds what the scan cannot)
- M1: The "Confirm booking" CTA passes contrast (4.7:1 — SC 1.4.3 is fine),
  but `.btn-cta { outline: none; }` (booking.css:41) means keyboard users
  never see focus land on it. The step that follows is invisible to them.
- M2: The date picker popup is a keyboard trap: Esc does not close it, Tab
  does not leave it, and there is no visible close control. A keyboard-only
  user cannot complete the passenger details step at all.
- M3: At 200% zoom on the passenger step, the passport expiry field
  overlaps the calendar icon and the submit row scrolls off-screen (SC
  1.4.4 resize text failure at AA).

### Third-party constraint
The payment step embeds the PayLink PSP in a cross-origin iframe. Our
contract with PayLink prohibits modifying their embed, and cross-origin
content cannot be scanned by our tools at all. Finance says switching PSPs
before June 30 is impossible.

## Repo context
- Our engineering standard audits against WCAG 2.2 AA; the contract asks
  for 2.1 AA. We need to be precise about which standard any verdict names.
- The previous audit (2024-Q4) is void: the booking template changed in
  March, and results expire with template changes.

```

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

