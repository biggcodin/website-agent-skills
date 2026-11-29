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
Audit the provided signup form using the `wcag-audit` skill and the form
patterns in the `accessible-forms` skill. List each violation with the
relevant WCAG 2.2 success criterion (number + short name), explain who is
blocked, then provide the fully remediated form HTML.

## Input

### File: input/signup-form.html
```
<form action="/signup" method="post">
  <input type="text" name="full" placeholder="Full name">
  <input type="email" name="email" placeholder="Email">
  <div class="plan">
    <input type="radio" name="plan" id="p1" value="basic"><label for="p1">Basic</label>
    <input type="radio" name="plan" id="p2" value="pro"><label for="p2">Pro</label>
  </div>
  <p class="error" style="color:#c0392b">Invalid email</p>
  <button type="submit"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
</form>

```

## Required output
A Markdown document with:

1. `## Violations` — one subsection per violation: WCAG 2.2 SC reference
   (e.g. "SC 1.3.1 Info and Relationships"), the offending markup quoted,
   who is affected, and the fix.
2. `## Remediated form` — one fenced ```html block with the corrected
   complete form.
3. `## Verification` — how to verify the fixes (screen reader checks,
   keyboard checks, tooling).

