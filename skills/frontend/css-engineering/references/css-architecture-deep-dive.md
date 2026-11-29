# CSS Architecture Deep Dive

Companion to the `css-engineering` skill. Consult when designing a stylesheet
system from scratch, migrating legacy CSS, or resolving disputes about cascade
behavior that the SKILL.md summary does not settle.

## 1. The cascade, precisely

Final winning declaration is determined by, in order:

1. **Origin and importance** — transition > UA !important > user !important >
   author !important > animation > author > UA.
2. **Cascade layers** — within the same origin, **later-declared layers beat
   earlier ones**; unlayered author styles beat all layered styles.
3. **Specificity** — only a tie-breaker within the same layer, not across
   layers. This is the property that makes layers powerful: you can place a
   `h2 {}` (0-0-1) in a later layer to beat `.article .body h2` (0-2-1) in an
   earlier one.
4. **Source order** — final tie-breaker.
5. **`revert-layer`** — a declaration that rolls back to the value the previous
   layer would have produced; the correct tool for opt-out, not `!important`.

Practical consequence: **place the weaker system in an earlier layer**, and
specificity stops mattering across boundaries. A reset at layer 1 can never
beat a component at layer 5 regardless of selectors.

## 2. Layer model reference

Recommended six-layer order and the rules each may contain:

| Layer | Contains | Specificity cap | `!important` |
|-------|----------|-----------------|--------------|
| `reset` | Normalize browser defaults | 0-0-1 | never |
| `tokens` | `:root` custom properties only | 0-0-1 (pseudo) | never |
| `base` | Element defaults (`h1`, `p`, `a`, forms) | 0-0-1 | never |
| `layout` | Page scaffolding, grid/flex containers | 0-1-0 | never |
| `components` | Block styles, variants, states | 0-2-0 | never |
| `utilities` | Single-purpose overrides (`u-visually-hidden`) | any | allowed |

Rules:

- Unlayered CSS is a quarantine zone: one file (`overrides.css`), reviewed per
  commit, target size zero.
- Component styles must not target element selectors inside another component
  (`.card p`) — add a class to the `p` instead. Cross-component element
  targeting is the top cause of cascade fights.
- `@layer` blocks can be appended later (`@layer components { … }`) without
  redefining order; declare the order once in the entry file.

## 3. Naming conventions

| Scheme | Example | Use when | Avoid when |
|--------|---------|----------|------------|
| BEM | `.media__caption--highlighted` | Plain global CSS, design systems | Framework scopes classes already |
| CSS Modules hash | `.Media-caption` | Component-scoped styles | Global utility needs |
| Prefix utilities | `.u-hidden`, `.is-active` | State + helpers across schemes | You have no layer model |

Consistency rules:

- One primary scheme; utilities keep a `u-` prefix and `is-`/`has-` for state
  regardless of scheme.
- Names describe role, not appearance: `.btn--emphasis-high`, never
  `.btn--red` (tokens change; "emphasis" persists).
- Data attributes may carry state hooks for JS: `[data-open="true"]`, but
  styling prefers `.is-open` so styling and JS contracts stay separate.

## 4. Design tokens

### Token taxonomy (name by role, not value)

| Tier | Example | Definition |
|------|---------|------------|
| Primitive | `--gray-800`, `--space-4` | Raw scales; never used by components directly |
| Semantic | `--color-text-primary` | Maps primitive → role; dark mode swaps this tier only |
| Component | `--card-border-radius` | Optional; components read semantic tokens |

### Rules

- Components may consume **semantic** (and their own component) tokens only.
  Lint rule: ban raw hex/`rgb(`/`px` in component layers.
- Theme switching (dark mode, density) redefines the semantic tier —
  component CSS never changes.
- Spacing/radius/type scales come from one module; one-off values are bugs.
- Keep the token count audited: > ~200 semantic tokens usually means
  near-duplicates (audit with a JSON/dictionary export and dedupe pass).

## 5. Modern layout

### Flex vs grid

| Signal | Tool |
|--------|------|
| Content-driven track sizing along one axis | flex |
| Fixed template, items placed in 2-D cells | grid |
| Overlap (layers, offset badges) | grid (same cell) |
| Wrapping rows with orphan handling | flex with `flex-wrap`, or grid `auto-fit` |

### Subgrid

Use when nested content must inherit the parent's tracks — card decks where
titles/buttons must align across cards despite varying content:

```css
.deck { display: grid; grid-template-columns: repeat(3, 1fr); }
.card { display: grid; grid-row: span 3; grid-template-rows: subgrid; }
/* title, meta, footer rows align across all three cards */
```

Fallback: fixed `min-height` per row-group; log an upgrade task.

### Container queries

Use when a component's layout depends on the **space it gets**, not the
viewport — sidebar widgets, cards in variable columns:

```css
.card__body { container-type: inline-size; }
.card { container: card / inline-size; }
@container card (min-width: 480px) { .card { grid-template-columns: 1fr 2fr; } }
```

Migration rule: any media query styling a **reusable component's internals**
becomes a container query; page chrome (global nav, footer columns) stays on
media queries.

### Modern features worth adopting

- `:has()` — parent/previous-sibling selection: `form:has(input:invalid)`
  (use for state styling that previously needed JS class toggling).
- `clamp()` — fluid type/spacing: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)`.
- `aspect-ratio`, `gap` (also in flex), `inset`, logical properties
  (`padding-inline`, `margin-block`) for i18n-safe spacing.
- `color-mix()` / `oklch()` for token-derived shades without extra tokens.

## 6. Critical CSS and loading

1. Identify above-the-fold CSS for top routes (render head + hero only).
2. Inline it in `<head>` under 14 KB compressed; mark the rest
   `<link rel="preload" as="style" onload=…>` or use your bundler's extraction.
3. Never leave a render-blocking stylesheet that is not critical.
4. Verify in the performance panel: FCP improvement recorded; no FOUC by
   checking first paint screenshot in traces.

## 7. Style isolation strategies

| Scenario | Strategy |
|----------|----------|
| Third-party widget on our page | Shadow DOM; give it a host slot element |
| Our page inside unknown host (embeds) | `@scope` or root-scoped class + `all: revert` on reset |
| CSS-in-JS migration | Map emotion/styled layer onto `components` layer; keep runtime once |
| Micro-frontends | Each team ships one layer (`components-acme`); global tokens shared via `tokens` layer |

## 8. Migration playbook (legacy → layered)

1. Add the `@layer` order declaration; wrap existing files into layers **as
   they are** (no selector rewrites yet). This alone stops new `!important`.
2. Add stylelint: specificity caps, `declaration-no-important` (utilities
   exempt), raw-value bans.
3. Move `:root` variables into the `tokens` layer; add missing semantic tiers.
4. Delete `!important` one rule at a time by relocating the intended winner to
   a later layer.
5. Fix cross-component element selectors by adding classes.
6. Only after 1–5: consider selector refactors, naming normalization, and
   container-query conversions. Never combine steps.

## 9. Audit checklist

- [ ] Single `@layer` order declaration; unlayered file targets zero lines.
- [ ] Specificity caps enforced by stylelint, `!important` only in utilities.
- [ ] Semantic token tier exists; dark mode changes tokens only.
- [ ] No cross-component element selectors; state via `is-`/`has-` classes.
- [ ] Reusable components use container queries where layout is space-driven.
- [ ] Critical CSS inlined (< 14 KB) and non-blocking on top routes.
- [ ] Third-party styles isolated behind a documented boundary.
