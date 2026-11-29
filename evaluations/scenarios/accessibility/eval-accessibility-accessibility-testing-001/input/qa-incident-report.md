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
