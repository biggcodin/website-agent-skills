# Accessibility Standards

Shared WCAG-aligned baseline for all skills that touch user-facing interfaces.
Canonical quick reference: [WCAG 2.2 quick reference](../references/wcag-2-2-quick-reference.md).

## Conformance target

- Default target: **WCAG 2.2 Level AA**.
- Level A failures are defects, not suggestions.
- AAA criteria are aspirational; adopt where cheap (contrast, reading order).

## The four principles (POUR) as working rules

1. **Perceivable** — information must be available to sight, hearing, or touch.
   - Every image has meaningful alt text; decorative images use empty alt.
   - Color is never the only carrier of meaning.
   - Text contrast ≥ 4.5:1 (normal), ≥ 3:1 (large text, UI components).
2. **Operable** — everything works without a mouse.
   - All functionality reachable by keyboard; visible focus indicators.
   - No keyboard traps; skip links to main content.
   - Touch targets ≥ 24×24 px (WCAG 2.2 minimum; 44×44 preferred).
3. **Understandable** — content and controls behave predictably.
   - `lang` attribute set; clear labels and instructions.
   - Consistent navigation and identification across pages.
   - Errors are described in text with correction guidance.
4. **Robust** — works with current and future assistive technology.
   - Valid, semantic HTML first; ARIA only to fill genuine gaps.
   - Name, role, value exposed for all custom widgets.
   - Status messages announced via live regions or roles.

## Semantic HTML first, ARIA second (and the ARIA rule)

The first rule of ARIA: **do not use ARIA if a native element works.**

- Buttons: `<button>`, not `<div role="button">`.
- Links navigate; buttons act. Never swap them.
- Native `<input type="...">`, `<select>`, `<textarea>`, `<table>`,
  `<nav>`, `<main>`, `<header>`, `<footer>` before any custom markup.

## Testing floor (all UI work)

- [ ] Keyboard-only pass through the primary flow: tab order, focus visibility,
      Enter/Space activation, Esc closes overlays.
- [ ] One screen reader smoke test (VoiceOver on macOS/iOS or NVDA on Windows)
      for new components: names announced, states announced, no dead ends.
- [ ] Automated scan (axe-core or Lighthouse) — zero critical violations.
- [ ] Contrast checked for text, icons, focus rings, and state indicators.
- [ ] 200% zoom or 320px width: no loss of content or function.
- [ ] `prefers-reduced-motion` respected for all animation.

## Reporting format

```
## Accessibility findings
### [WCAG SC x.x.x, Level] Title
- Location: file/line or selector
- Issue: what a user with which disability experiences
- Criterion: SC number and name
- Fix: concrete code change
- Severity: blocker / critical / major / minor
```

Prioritize by user impact: blockers (cannot complete task) > critical (major
friction) > major (workaround exists) > minor (annoyance).
