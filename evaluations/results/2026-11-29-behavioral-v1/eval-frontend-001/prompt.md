# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/semantic-html
```markdown
---
name: semantic-html
description: >-
  Chooses correct HTML elements: document outline, landmarks, heading
  hierarchy, buttons vs links, lists, tables, figures, and form semantics.
  Use when writing or reviewing markup, fixing div soup or fake buttons, or
  improving accessibility and SEO of page structure.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: html, semantics, accessibility, seo, landmarks
  related: css-engineering, frontend-testing, component-architecture
---

# Semantic HTML

## Purpose

Produce markup whose element choice is defensible: every interactive element
announces correctly to assistive tech, every landmark is unique and purposeful,
headings form a navigable outline, and crawlers receive structure they can
rank. Output is corrected HTML plus a review list of remaining violations.

## When to use

- Writing new page or component markup.
- Reviewing HTML for accessibility/SEO structure issues.
- Fixing "div soup", fake buttons, or heading-order warnings from linters.
- Converting visual-only markup into element-correct markup.

## When not to use

- ARIA for custom widgets with no native equivalent — read
  `../../../standards/accessibility-standards.md` first, then apply; this skill
  covers the native-element subset.
- Visual styling decisions (use `css-engineering`).
- Meta tags, canonical URLs, structured data (use the SEO domain skills).

## Prerequisites

- Rendered DOM access (not just source — JS-generated markup counts).
-axe-core or similar linter available for the verification step.
- Known page purpose per landmark (which region is "main", which is nav).

## Procedure

1. **Build the landmark skeleton first.** One `<header>`, one `<nav>` per
   distinct menu, one `<main>` (never nested, always exactly one per page),
   `<aside>` for tangential content, `<footer>`. Add `aria-label` when a page
   has 2+ of the same landmark (`<nav aria-label="Footer">`).
2. **Fix the outline.** Exactly one `<h1>`. Heading levels never skip down
   (h2 → h4) although skipping up (h4 → h2) is legal. Sections without visible
   headings use `aria-labelledby` to an existing heading rather than new text.
3. **Classify every interactive element** using the table below. The single
   most common violation: click handlers on `<div>`/`<span>`.
4. **Restore native list/table/figure semantics**: `<ul>/<ol>` only for real
   lists (not for layout grids), `<table>` only for tabular data with
   `<th scope>`, `<figure>/<figcaption>` for self-contained media references.
5. **Mark up forms semantically**: every input has a programmatic
   `<label for>` (placeholder is not a label); group related controls with
   `<fieldset>/<legend>`; set `type` per input (`email`, `tel`, `number`) and
   wire `<label>` error messages with `aria-describedby`.
6. **Replace anti-patterns** found by grep: `<div onclick=` → button or link;
   `<a href="#">` that never navigates → `<button>`; `<div role="button">`
   without keyboard handler → `<button>`; `<b>/<i>` for emphasis →
   `<strong>/<em>`.
7. **Re-run the outline** in the browser accessibility tree (DevTools →
   Accessibility panel) and confirm landmarks/heading tree match intent.

Element choice table (Step 3):

| Behavior | Correct element | Wrong pattern to replace |
|----------|-----------------|--------------------------|
| Navigates to a URL (even SPA route) | `<a href="…">` | `<button onClick={navigate}>` |
| Triggers an action in place (submit, toggle, dialog) | `<button>` (type: `button|submit|reset`) | `<a href="#">`, `<div onclick>` |
| Text selection or copy target | plain text, not interactive | `<button>` around copy-only text |
| Opens new tab to external site | `<a href target=_blank rel="noopener">` | JS `window.open` on click |

## Decision guidance

| Situation | Action |
|-----------|--------|
| Card is fully clickable and contains a link | Stretch `<a>` over card; keep inner text real elements |
| Icon-only control | `<button aria-label="Close">` with SVG `aria-hidden` |
| Progress/status of an async task | `<progress>`, `<output>`, or `role="status"` region |
| Collapsible section | `<details>/<summary>` unless animated accordion needs ARIA |
| Data grid with sortable columns | `<table>` + `<th aria-sort>`; not ARIA grid unless selection model required |
| Decorative image | `<img alt="">`; content image gets descriptive alt |
| List built only for flexbox layout | Replace with CSS grid on plain `<div>`s |

## Verification

- `npx axe` (or axe DevTools) reports zero `button-name`, `landmark-unique`,
  `heading-order`, `label` violations on every touched page.
- Accessibility tree shows exactly one `main`; heading levels are monotonic.
- `grep -nE '<div[^>]*onclick|<a[^>]*href="#["]'` over the source returns no
  interactive-element hits.
- Keyboard pass: every control reachable with Tab, `Enter`/`Space` activates
  buttons, focus outline visible (see accessibility standards).
- HTML validator (W3C) passes without duplicate IDs or invalid nesting
  (`<div>` inside `<p>`, interactive inside interactive).

## Failure handling

- Native element cannot express the widget (e.g. combobox): fall back to ARIA
  pattern from the accessibility standards and note the exception.
- Design requires non-visual heading placement: keep the semantic heading and
  hide it visually with a visually-hidden utility class — never delete it.
- Legacy template engine cannot emit `<main>` everywhere: use
  `role="main"` on the wrapper and log a migration task.
- Ambiguous classification (action that also navigates): navigation wins →
  use `<a>`; in-place state change wins → `<button>`.

## Limitations

- Does not cover ARIA widget patterns in depth (combobox, tree, grid roles).
- SEO benefit is indirect: semantics improve crawlability but rankings depend
  on the SEO domain skills.
- Grep-based anti-pattern detection misses runtime-injected handlers.

## Completion criteria

- Landmark skeleton, single h1, monotonic headings on every touched page.
- Zero fake buttons/links; every input labeled; tables have scoped headers.
- axe audit clean on the affected routes; keyboard pass recorded.

```

### SKILL: frontend/component-architecture
```markdown
---
name: component-architecture
description: >-
  Structures UI components: granularity rules for splitting, composition over
  configuration, props design, headless vs presentational separation, and
  error boundary placement. Use when designing new components, refactoring
  bloated components, or fixing prop drilling and boolean-flag proliferation.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: components, composition, props, reusability
  related: frontend-architecture, state-management, semantic-html
---

# Component Architecture

## Purpose

Turn vague component design into enforceable rules: when to split a component,
how to shape props so they scale, when to use composition instead of
configuration, and where error boundaries must sit. Output is refactored or
newly scaffolded components that pass the verification checklist below.

## When to use

- A component exceeds ~200 lines or accepts ≥ 5 boolean props.
- Designing a new reusable component for a shared UI library.
- Two components are near-duplicates and a shared abstraction is proposed.
- Deciding where an error boundary or `key` belongs.

## When not to use

- Choosing app-wide folder structure (use `frontend-architecture`).
- Styling questions beyond component API (use `css-engineering`).
- Global state placement (use `state-management`).

## Prerequisites

- Framework pinned (React-like component model assumed for snippets).
- Existing component inventory if refactoring (names, prop lists, line counts).
- Accessibility requirements per `../../../standards/accessibility-standards.md`.

## Procedure

1. **Measure before splitting.** Extract the component's props list. Splitting
   triggers: > 200 lines including JSX, ≥ 5 booleans in props, ≥ 3 levels of
   prop drilling to reach a leaf, or `useEffect` count > 2 with unrelated
   concerns.
2. **Split along state boundaries, not visual ones.** A split is justified when
   the child can own its own state or receive fewer props than the parent
   passes today. Do not split purely for file size.
3. **Replace boolean-prop explosions with variants.** If you find
   `<Button primary large loading outline />`, switch to a discriminated
   variant API (see code pattern) and cap simultaneous booleans at 1 per
   component.
4. **Compose instead of configuring.** When adding a prop to accommodate new
   content (e.g. `footerText`, `footerIcon`, `footerAlign`), replace the trio
   with a `footer` slot (children/prop taking nodes) first.
5. **Apply the headless/presentational split** when one behavior is reused
   across ≥ 2 UI shapes: extract the logic (state machine, keyboard handling,
   fetch) into a hook or headless component; keep DOM structure in the
   presentational layer.
6. **Colocate.** Component file, its styles, its tests, and its single-use
   helpers live in the same folder. Promote to shared `ui/` only when a second
   consumer exists (rule of two, not rule of one).
7. **Set list keys to stable IDs** (`item.id`), never array index, whenever
   the list can reorder, filter, or insert. Index keys are acceptable only for
   static, append-only lists where items never change identity.
8. **Place error boundaries** at: each route, around each third-party widget,
   and around any subtree fetching its own data. Never wrap individual leaf
   buttons; boundary density should map to failure isolation, not file layout.

Variant prop pattern (Step 3):

```tsx
type ButtonProps =
  | { variant: "solid"; emphasis: "high" | "low" }
  | { variant: "link"; external?: boolean }
  | { variant: "ghost" };

function Button(props: ButtonProps) { /* … */ }
// <Button variant="solid" emphasis="high" /> — impossible states unrepresentable
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| 2 similar components, both stable | Duplicate is fine; do not abstract yet |
| 2 similar components, both changing in lockstep | Extract shared headless hook |
| Prop only ever passed down unchanged 3+ levels | Reroute: state management or composition slot |
| New prop needed for custom content | Slot/children prop, not a config prop |
| Component needs 2+ booleans to render | Variant union type refactor |
| List item has local edit state | Key by stable ID; verify state persists across reorder |
| Child throws on network failure | Parent owns an error boundary around that child |

## Verification

- Each refactored component: prop count reduced or documented, no component
  with ≥ 2 independent booleans.
- TypeScript compiles with `strict`; removed props produce compile errors at
  every call site (proof no dead props remain).
- Test by reordering a mutable list in the component test: input state stays
  attached to the correct item (proves key correctness).
- Kill one child of a boundary-wrapped subtree in a test: sibling subtree still
  renders, fallback shows for the failed one only.
- Shared `ui/` contains no component with exactly one import site.

## Failure handling

- Refactor breaks many call sites: do them mechanically in one commit
  (type errors enumerate them); do not keep deprecated props as a bridge.
- Composition candidate turns out to need framework context: move the context
  provider up one level rather than prop-drilling through the slot.
- Headless hook grows framework-specific DOM calls: split into headless hook +
  tiny adapter; do not re-inline logic.
- Can't decide split boundary: split at the point where the parent stops
  owning state, and re-evaluate after first consumer feedback.

## Limitations

- Snippets use React conventions; map `children`/`useEffect` to framework
  equivalents (slots, lifecycle hooks) when applying elsewhere.
- Does not cover visual design systems or token naming (use `css-engineering`).
- Cannot detect "rule of two" candidates across repositories.

## Completion criteria

- No component violates the split triggers from Step 1 without a documented
  exception.
- All mutable list renderings key by stable ID.
- Error boundaries exist per route and per third-party subtree.
- Shared component folder contains only components with ≥ 2 consumers.

```

## Task
The provided page is built with generic `<div>` elements and inline styles.
Apply the `semantic-html` skill to rewrite it as clean, semantic HTML while
preserving the visible content and structure. Provide the full rewritten
HTML plus a short change list explaining each semantic decision.

## Input

### File: input/div-soup.html
```
<div class="top">
  <div class="logo">ShopFast</div>
  <div class="links">
    <a href="/">Home</a> | <a href="/deals">Deals</a> | <a href="/contact">Contact</a>
  </div>
</div>
<div class="content">
  <h1>Summer sale</h1>
  <h4>Up to 40% off running gear</h4>
  <p>Prices drop for one week only. Free shipping on orders over $75.</p>
  <div class="products">
    <div class="product" style="border:1px solid #ccc">
      <h4>Trail runner</h4>
      <p>$59.00</p>
      <button>Buy</button>
    </div>
    <div class="product" style="border:1px solid #ccc">
      <h4>Windbreaker</h4>
      <p>$89.00</p>
      <button>Buy</button>
    </div>
    <div class="product" style="border:1px solid #ccc">
      <h4>Hydration pack</h4>
      <p>$45.00</p>
      <button>Buy</button>
    </div>
  </div>
</div>
<div class="bottom">&copy; 2026 ShopFast &middot; <a href="/terms">Terms</a> &middot; <a href="/privacy">Privacy</a></div>

```

## Required output
A Markdown document with:

1. `## Rewritten HTML` — one fenced ```html block containing the complete
   rewritten page.
2. `## Change list` — bullet list mapping each change to the reason
   (which element/attribute and why).

