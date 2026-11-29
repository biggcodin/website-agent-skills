# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:33:44Z_

---

## Token fixes
- **Primitive tokens**: Convert value-named tokens to hue-lightness/numeric naming:
  - `space-16px` → `space-400` (400 = 16px on the spacing scale)
  - `radius-8` → `radius-200` (200 = 8px on the radius scale)
  - `color-blue-bright` → `blue-300` (300 = lighter shade)
  - `color-blue-dark` → `blue-700` (700 = darker shade)
  - `size-huge` → `size-800` (800 = largest size tier)
  
- **Semantic tokens**: Create meaning-based layer that features must consume:
  - `bg-primary` → `blue-700` (for primary backgrounds)
  - `text-primary` → `blue-700` (for primary text)
  - `border-primary` → `blue-700` (for primary borders)
  - `spacing-md` → `space-400` (for medium spacing)
  - `radius-md` → `radius-200` (for medium corners)
  
- **Component tokens**: Add for components needing stable overrides:
  - `chip-bg-primary` → `bg-primary`
  - `chip-text-primary` → `text-primary`
  - `chip-spacing-sm` → `space-300`
  - `chip-spacing-md` → `space-400`
  
- **Rule for primitive imports**: The 14 components importing `color-blue-dark` directly must be migrated to consume semantic tokens (`text-primary`, `bg-primary`, etc.) within one quarter. This is a breaking change requiring a major version bump with a codemod.

## Chip API
| Prop | Type | Values | Default |
|---|---|---|---|
| `variant` | enum | primary, secondary, ghost | primary |
| `size` | enum | sm, md, lg | md |
| `iconStart` | slot | — | — |
| `iconEnd` | slot | — | — |
| `disabled` | boolean | — | false |

**States required**: default, hover, focus, active, disabled (per interaction-design state matrix)

**Not customizable**: internal padding, typography scale, focus ring (token-driven only), border radius (token-driven only)

**Named slots**: `iconStart` and `iconEnd` for structured content

**No passthrough**: No `style` or `className` props for internal styling

**Scope decision**: With only 1 current use case (analytics team filter bar), the Chip should not be built as a system component. The analytics team should implement it as a one-off component with written justification. If a second team requests it within the next quarter, reassess for system inclusion.

## Versioning & deprecation
- **v2.3.0 reclassification**: Should be a major version (v3.0.0) not minor, as it contained a breaking change (Button variant rename). Maintainer's attempt to avoid version bump violated semver.

- **Correct Alert deprecation path**: 
  1. Deprecate in v2.3.0 (should have been v3.0.0) with console warning and docs note
  2. Keep in package for at least 2 minor releases (v3.1.0 and v3.2.0)
  3. Remove earliest at v4.0.0 (next major)
  4. Never sooner than 2 minor releases after deprecation

- **v2.3.1 status**: Should be v3.0.1 (patch) and contain the Alert component with deprecation warning. The hotfix was a violation of the deprecation policy.

## Adoption plan
- **Token coverage**: 62% → ≥90%
  - First action: Audit top 5 screens with most hard-coded values (`#4A90D9` and `padding: 16px`)
  - Create codemod for `#4A90D9` → `text-primary`
  - Create codemod for `padding: 16px` → `space-400`
  - Block PRs with hard-coded values after 2 weeks

- **Component reuse**: 54% → ≥80%
  - First action: Audit top 10 screens with most custom components
  - Identify patterns that should be system components
  - Create exemption log for one-offs (max 3 with written justification per quarter)

- **Drift**: 9 → ≤3
  - First action: Review the 9 new one-off components from last quarter
  - Require written justifications for each; remove those without valid reasons
  - Implement component creation approval process for new components

## Docs gaps
For each of the 5 undocumented components, docs pages must include:
- [ ] Purpose + explicit "when NOT to use" section
- [ ] Live demo: all variants × states reachable
- [ ] Props table with types and defaults
- [ ] Keyboard map: focus order, Enter/Space behavior, Escape handling
- [ ] Do/don't examples (≥1 each, with screenshots)
- [ ] Changelog link and last-reviewed date

**ChartTooltip request verdict**: Per the build-vs-one-off decision table, this should not be promoted to the system. It's used in only 1 place (analytics team), and reimplements formatting already in the system's `Number` component. The analytics team should continue using it as a one-off component with written justification.
