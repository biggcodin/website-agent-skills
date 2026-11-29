# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:15Z_

---

## Layer plan
- **Layer 0** — eslint-plugin-jsx-a11y with warnings treated as errors on changed files, run on every PR. Catches missing alt text, unlabeled inputs, and `href="#"` before review.
- **Layer 1** — jest-axe per interactive component including open/error states, run in unit tests on every PR. Covers component-level a11y violations.
- **Layer 2** — AxeBuilder with tags wcag2a,wcag2aa,wcag21a,wcag21aa on critical routes per PR and full route inventory nightly. Catches contrast and structural issues.
- **Layer 3** — Scripted manual keyboard pass on every PR touching a flow. Validates tab order, focus traps, and visible focus indicators.
- **Layer 4** — Screen reader smoke test per release with recorded transcript. Verifies name/role/value announcements and live regions.
- **Layer 5** — Paid user testing with 2-3 disabled participants per major release. Uncovers usability gaps and flow confusion for AT users.

## Incident mapping
- **INC-2025-041** — Checkout promo-code dialog traps keyboard users. Caught by: Layer 3 (manual keyboard pass)
- **INC-2025-038** — Promo banner contrast regressed after palette refresh. Caught by: Layer 2 (e2e axe scan) + token-level contrast tests
- **INC-2025-033** — Cart counter updates are silent for screen reader users. Caught by: Layer 4 (screen reader smoke test)
- **INC-2025-029** — Missing alt text on CMS-uploaded images. Caught by: Layer 0 (lint rules) + Layer 1 (jest-axe)
- **SupportChat widget excluded from scans** — Third-party iframe violations. Caught by: Documentation + vendor issue filing

## CI gate & evidence
- Add `--exit` flag to axe nightly scan and remove `continue-on-error` to block merge on violations
- Document third-party exclude list in repo with justification for each exclusion
- File vendor issue for SupportChat widget focus trap violations
- Demonstrate gate by seeding a violation locally and verifying CI fails
- Add keyboard-pass item to PR checklist
- Implement route/state inventory auto-registration for new routes in scans

## What automation cannot catch
- Focus traps and keyboard navigation issues require manual Layer 3 testing
- Screen reader announcement accuracy and live region updates need Layer 4 validation
- Complex flow confusion for disabled users only emerges in Layer 5 testing
- Visual contrast issues in dynamic content evade automated checks without token tests
- Third-party widget accessibility problems require manual verification despite exclusions
- Real-world usage patterns with assistive technologies cannot be simulated by tools
