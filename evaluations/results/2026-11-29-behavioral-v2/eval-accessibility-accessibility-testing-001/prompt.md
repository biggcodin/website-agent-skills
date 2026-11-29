# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: accessibility/accessibility-testing
```markdown
---
name: accessibility-testing
description: >-
  Sets up a layered accessibility regression strategy: automated axe checks
  in CI and unit tests (jest-axe concept), a scripted manual keyboard pass,
  a screen reader smoke test, contrast tooling, user testing with disabled
  people, and regression prevention via linting rules and a PR checklist.
  Use when adding a11y tests to CI, fixing recurring a11y regressions, or
  establishing a team testing practice.
license: MIT
metadata:
  domain: accessibility
  version: "1.0.0"
  author: website-agent-skills
  tags: testing, ci, jest-axe, regression, linting, checklist
  related: wcag-audit, accessible-components, keyboard-screen-reader
---

# Accessibility Testing Strategy

Prevents accessibility regressions with a layered defense: cheap automated
checks on every commit, structured manual passes on changed flows, and
periodic human testing. Automation gates, humans judge — the layers are
ordered by cost so the expensive ones run rarely and find what robots miss.

## When to use

- Adding a11y checks to CI for the first time, or after a bad release.
- The same class of a11y bug keeps coming back through review.
- Onboarding a team to a repeatable a11y testing routine.
- Planning a release: what gets tested by whom, and when.

## When not to use

- One-off conformance verdict with severities: wcag-audit.
- Fixing a specific widget, form, or page: the build skills.
- Performance or SEO testing: those domains have their own skills.

## Prerequisites

- Node 18+; test runner (Jest/Vitest) and e2e runner (Playwright or Puppeteer).
- CI pipeline that can fail builds.
- For manual layers: the keyboard-screen-reader skill scripts.
- A route/state inventory (which pages, which dynamic states).

## Procedure

1. Layer 0 — lint rules (catches issues before code review):

   ```bash
   npm i -D eslint-plugin-jsx-a11y
   ```

   Enable the recommended ruleset (alt text, label association, no
   `href="#"`, no autofocus, no redundant roles) and treat warnings as
   errors on changed files.

2. Layer 1 — unit/integration tests with axe (jest-axe concept):

   ```js
   import { axe } from 'jest-axe';

   test('pricing card has no a11y violations', async () => {
     const { container } = render(<PricingCard plan="pro" />);
     const results = await axe(container);
     expect(results).toHaveNoViolations();
   });
   ```

   Cover each interactive component in isolation, including its open and
   error states.

3. Layer 2 — e2e axe scan of critical routes and states:

   ```js
   const { AxeBuilder } = require('@axe-core/playwright');
   const results = await new AxeBuilder({ page })
     .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
     .analyze();
   expect(results.violations).toEqual([]);
   ```

   Scan logged-out and logged-in states; exclude known third-party iframes
   with an explicit `disableRules`/exclude list, documented in the repo.

4. Layer 3 — manual keyboard pass on changed flows: run the scripted
   walkthrough in keyboard-screen-reader (skip link, tab order, traps,
   visible focus). Every PR touching a flow gets this ~10-minute pass.
5. Layer 4 — screen reader smoke test per release: VoiceOver or NVDA over
   the changed journeys; verify name/role/value announcements and live
   regions. Record or transcribe as evidence.
6. Layer 5 — testing with disabled users, 2-3 participants per major
   release cycle: recruit through disability organizations; pay
   participants; give them real tasks ("buy this item with your own setup").
   Log friction separately from automated findings — this layer finds
   usability gaps no scanner can.
7. Contrast tooling: devtools color picker on design tokens in PR review;
   run token-level contrast tests in CI when palettes change.
8. Regression prevention: keep a PR checklist item ("keyboard pass done"),
   gate CI on the axe exit code (`--exit` flag), and keep the route/state
   inventory in sync so new routes get scans automatically.

## Decision guidance

| Issue class | Caught by layer |
|-------------|-----------------|
| Missing alt, unlabeled input | 0 (lint) + 1/2 (axe) |
| Contrast below threshold | 2 (axe) + token test |
| Focus trap, invisible focus | 3 (manual keyboard) only |
| Wrong SR announcement | 4 (screen reader) only |
| Confusing flow for AT users | 5 (user testing) only |
| Recurring lint violations | 0 + PR checklist |

| Situation | Action |
|-----------|--------|
| Violation inside third-party iframe | Document, exclude from gate, file vendor issue |
| axe flaky on animated components | Disable animations in test env; re-run |
| Manual pass skipped under deadline | Merge blocked for flows, not cosmetic PRs |
| New route added | Auto-register it in the e2e scan inventory |

## Verification

- CI demonstrably fails on a seeded violation (revert one fix locally).
- `npx axe http://localhost:3000 --tags wcag2a,wcag2aa --exit` is wired into
  the pipeline or pre-merge script.
- Keyboard pass log and SR smoke transcript exist for the latest release.
- User testing notes exist for the last major release with raw quotes.

## Failure handling

- jest-axe unavailable for the stack: run axe against rendered HTML strings
  or via the e2e layer only — keep at least one automated gate.
- CI too slow with full-route scans: scan critical routes on every PR, the
  full inventory nightly.
- Team cannot recruit users with disabilities: use the OS-level AT smoke
  tests plus external audit annually; be honest about the gap.

## Limitations

- Automation finds roughly a third of WCAG failures; layers 3-5 are not
  optional garnish, they carry the human-judgment findings.
- jest-axe checks rendered output at a point in time; state-dependent bugs
  still need e2e/manual coverage.
- User testing with 2-3 people is directional, not statistically valid.

## Completion criteria

- [ ] Lint a11y rules active; violations block merge on changed files.
- [ ] axe runs in unit tests for core components and e2e for key routes.
- [ ] CI gate proven by a seeded-failure demonstration.
- [ ] Keyboard + SR manual passes scheduled per release with evidence.
- [ ] User testing cadence agreed and first session planned.
- [ ] PR checklist includes the keyboard-pass item.

## References

- ../../../standards/accessibility-standards.md — repo requirements.
- ../../../standards/engineering-standards.md — CI and PR conventions.
- ../../../references/wcag-2-2-quick-reference.md — tags for scan scopes.

```

## Task
You are the QA lead for the Example Shop storefront. The Q3 retro handed you
an incident report showing that the team's testing practice is one
automated layer with no gate, while focus traps, silent screen reader
updates, and contrast regressions keep reaching customers. Using the
accessibility-testing skill, turn that report into a concrete, layered
testing plan: which layer catches which incident class, how the CI gate is
actually wired so violations block a merge, and an honest statement of what
automation alone can never catch.

## Input

### File: input/qa-incident-report.md
```
# Accessibility QA — incident review and current testing state

Prepared for the Q3 engineering retro by Priya N. (QA lead).
Product: Example Shop storefront (Next.js, ~40 routes; checkout is 5 steps).

## Current testing setup

- CI runs Lighthouse on the staging homepage on every PR; the score is
  posted to Slack. Current score: 96.
- axe-core runs nightly across the full route list via a Playwright script.
  Violations are posted to the #a11y channel. Nobody is assigned to triage.
- Manual accessibility testing is ad-hoc: whoever remembers, before releases
  that "feel risky". There is no script, no log, no owner.
- No screen reader testing has happened since 2023. No sessions with
  disabled users have ever been scheduled or paid for.
- Contrast is checked visually by designers "when they remember". There are
  no token-level contrast tests.

## CI configuration (excerpt, .github/workflows/a11y.yml)

```yaml
- name: Nightly accessibility scan
  run: |
    npx axe http://staging.example.com --tags wcag2a,wcag2aa
    npx lighthouse http://staging.example.com --only-categories=accessibility
  continue-on-error: true   # added in March: red X icons annoyed the team
```

Note from DevOps: the axe step has never used an exit-code flag; even when
violations are found, the pipeline step is marked as skipped-with-warning
and merges proceed.

## Incidents this quarter

### INC-2025-041 — Checkout promo-code dialog traps keyboard users (HIGH)
Support received two complaints from keyboard-only users: after opening the
"Apply promo code" dialog, Tab cycles inside the dialog forever, Esc does
nothing, and the only escape is a full page reload, which empties the cart.
No automated scan reported anything. Found by support, not by any test.

### INC-2025-038 — Promo banner contrast regressed after palette refresh (MEDIUM)
The spring palette change took banner body text to 3.1:1. It shipped on
May 2; a low-vision tester in the usability recruiting pool flagged it
three weeks later. No test failed; the palette tokens are not covered by
any check.

### INC-2025-033 — Cart counter updates are silent for screen reader users (HIGH)
VoiceOver users report that adding an item produces no announcement, while
sighted users see the counter change. The Lighthouse score stayed 96
throughout. The counter re-renders a React component; no live region
exists.

### INC-2025-029 — Missing alt text on CMS-uploaded images, again (MEDIUM)
Third sprint in a row that marketing uploads ship with empty or filename
alt text. Code review catches some; two still reached production.

### Third-party: SupportChat widget excluded from scans (UNTRACKED)
Since March, the nightly axe script drops `.support-chat-frame` from the
scan scope because its violations made the report noisy. Nothing is
documented in the repo, and no issue has been filed with the vendor.

## Open questions from the team

- PM (quote): "Lighthouse says 96. Why do customers keep complaining?"
- Can we make the nightly scan actually block a release?
- Who runs the manual checks, what exactly do they run, and how do we
  prove it happened for the release notes?

```

## Required output
A Markdown document with exactly these four sections, in this order:

1. `## Layer plan` — one bullet per layer, labeled `Layer 0` through
   `Layer 5`, in the skill's cost order. Each bullet names what runs and
   when, with the concrete tooling the skill specifies: eslint-plugin-jsx-a11y
   with warnings treated as errors on changed files (Layer 0), jest-axe per
   interactive component including open/error states (Layer 1), AxeBuilder
   with tags wcag2a,wcag2aa,wcag21a,wcag21aa on critical routes per PR and
   the full inventory nightly (Layer 2), the scripted manual keyboard pass
   on every PR touching a flow (Layer 3), a screen reader smoke test per
   release with a recorded transcript (Layer 4), and paid user testing with
   2-3 disabled participants per major release (Layer 5).
2. `## Incident mapping` — one entry per incident (INC-2025-041, INC-2025-038,
   INC-2025-033, INC-2025-029, and the SupportChat exclusion). Each entry
   ends with a line of the form `Caught by: <layer(s)>` naming the layer or
   layers that reliably catch that class of issue. Manual-only classes
   (focus traps, screen reader announcements, user-facing flow confusion)
   must map to the human layer, not to any automated layer.
3. `## CI gate & evidence` — the concrete changes to the nightly job: add
   the `--exit` flag to the axe run, remove `continue-on-error` from the
   gate, document the third-party exclude list in the repo and file a vendor
   issue for SupportChat, prove the gate with a seeded-violation
   demonstration, add the keyboard-pass item to the PR checklist, and the
   route/state inventory rule so new routes get scanned automatically.
4. `## What automation cannot catch` — 3-6 bullets stating honestly which
   incident classes automation cannot detect and which human layer covers
   each.

Keep the whole document under 800 words.

