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
