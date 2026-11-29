# UI/UX Standards

Shared design baseline for all UI/UX skills. Skills reference this file for
cross-cutting conventions instead of repeating them.

## Process baseline

1. **Understand before designing.** Identify the user, their goal, the
   context of use, and the primary job-to-be-done. If missing, state
   assumptions explicitly.
2. **Design the flow before the pixels.** Information architecture and user
   flow precede visual design.
3. **Content is design.** Use realistic copy; lorem ipsum hides layout and
   hierarchy problems.
4. **Critique with reasons.** Every observation ties to a principle, a user
   impact, or a measurable criterion — never bare taste.

## Hierarchy and layout

- One primary action per view. Its prominence must exceed all other actions.
- Visual weight follows importance: size, contrast, position, whitespace.
- Left-to-right / top-to-bottom reading order matches task order for the
  target locale.
- Spacing is systematic: a single scale (e.g., 4/8/12/16/24/32/48/64) — no
  arbitrary pixel values.
- Alignment is deliberate: every element aligns to the grid or to another
  element with a stated reason.
- Proximity groups related items; equal spacing everywhere destroys grouping.

## Color

- Semantic colors are consistent across the product: success, warning, error,
  info each have exactly one meaning.
- Primary/secondary/tertiary roles are defined before use.
- Contrast: text ≥ 4.5:1, large text and UI boundaries ≥ 3:1
  (see [accessibility standards](accessibility-standards.md)).
- Dark mode is designed, not inverted: adjust elevation, saturation, and
  shadows; do not simply swap hex values.

## Typography

- Maximum two families; scale is modular (e.g., 1.25 ratio) and consistent.
- Body line length 45–75 characters; line height 1.4–1.6 for body text.
- Never convey meaning with color or italics alone.
- Headings form a document outline (h1 → h2 → h3, no skipped levels).

## Interaction rules

- Every interactive element looks interactive in its rest state.
- Feedback within 100 ms for any user action; never leave a click unanswered.
- Destructive actions require confirmation or undo.
- Errors appear next to their source, in text, with a recovery path.
- Disable vs. hide: disable with an explanation when the reason matters;
  hide when the action is irrelevant in context.

## Responsive and mobile-first

- Design the narrow viewport first, then enhance.
- Breakpoints come from content breakage, not device lists.
- Touch targets ≥ 44×44 px with ≥ 8 px spacing; hover never gates content.
- No horizontal scrolling at 320 px width.

## Consistency baseline

- Same action = same appearance everywhere in the product.
- Terminology is uniform (pick "Delete" or "Remove", not both).
- Empty, loading, error, and success states are designed for every view —
  never leave a state unwired.

## Critique output format

```
## Design review: <surface>
- Verdict: pass / pass-with-changes / needs-work
### Findings
| # | Location | Observation | Principle/impact | Severity | Suggested fix |
### What works well
### Priority order
```
