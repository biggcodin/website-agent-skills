# WCAG 2.2 Quick Reference

Shared quick reference for accessibility skills. Source of truth:
https://www.w3.org/TR/WCAG22/ — verify exact criterion wording there when
precision matters.

## Commonly invoked success criteria (AA target)

| SC | Name | AA requirement in practice |
|----|------|----------------------------|
| 1.1.1 | Non-text Content | Alt text for meaningful images; empty alt for decorative |
| 1.2.2 | Captions (Prerecorded) | Captions for prerecorded video |
| 1.3.1 | Info and Relationships | Structure conveyed by markup (headings, lists, labels, tables) |
| 1.3.5 | Identify Input Purpose | `autocomplete` for common personal fields |
| 1.4.1 | Use of Color | Color not the sole means of conveying information |
| 1.4.3 | Contrast (Minimum) | Text ≥ 4.5:1 (≥ 3:1 for ≥ 24px or 18.66px bold) |
| 1.4.4 | Resize Text | Content functional at 200% zoom |
| 1.4.10 | Reflow | No 2-D scrolling at 320 CSS px width |
| 1.4.11 | Non-text Contrast | UI components/graphical objects ≥ 3:1 |
| 1.4.12 | Text Spacing | Survives user spacing overrides (line/letter/paragraph) |
| 1.4.13 | Content on Hover or Focus | Hover/focus content dismissible, hoverable, persistent |
| 2.1.1 / 2.1.2 | Keyboard / No Keyboard Trap | Full keyboard operation; focus never stuck |
| 2.4.1 | Bypass Blocks | Skip link to main content |
| 2.4.3 | Focus Order | Order preserves meaning and operability |
| 2.4.7 | Focus Visible | Focus indicator always visible |
| 2.4.11 (2.2) | Focus Not Obscured | Focus not hidden by sticky content |
| 2.5.3 | Label in Name | Accessible name contains the visible label text |
| 2.5.7 (2.2) | Dragging Movements | All dragging actions have non-drag alternative |
| 2.5.8 (2.2) | Target Size (Minimum) | Targets ≥ 24×24 CSS px (or adequate spacing) |
| 3.1.1 | Language of Page | `lang` on `<html>` |
| 3.2.1 / 3.2.2 | On Focus / On Input | No context change on focus; predictable on input |
| 3.3.1 / 3.3.2 | Error Identification / Labels or Instructions | Errors in text; labels and instructions present |
| 3.3.7 (2.2) | Redundant Entry | Do not force re-entry of previously given info |
| 3.3.8 (2.2) | Accessible Authentication | No cognitive test (memorize/transcribe) without alternative |
| 4.1.2 | Name, Role, Value | Custom components expose name/role/value/state |

## Contrast math

- Relative luminance: linearize each RGB channel, L = 0.2126R + 0.7152G + 0.0722B
- Ratio = (L1 + 0.05) / (L2 + 0.05), lighter over darker
- Checkers: browser devtools, WebAIM contrast checker, axe-core

## Common ARIA patterns (verify at https://www.w3.org/WAI/ARIA/apg/)

Accordion, dialog, disclosure, menu, tablist, combobox, listbox — each has a
canonical pattern; implementing from memory invites name/role/value gaps.
Prefer native elements; adopt ARIA pattern markup when native is impossible.
