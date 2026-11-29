# Token Architecture Deep Dive

Supporting material for the design-systems skill. It specifies the three-tier token model in full: naming grammar, a complete example JSON for a fictional product, dark-mode layering, linting rules, migration procedure, and anti-patterns. Conventions here are the source of truth when SKILL.md and this file disagree on details (this file wins on token specifics).

## 1. The three tiers

| Tier | Answers | Example | Consumed by | May reference |
|---|---|---|---|---|
| Primitive | "What values exist?" | `color-blue-600` | Semantic tier only | Nothing |
| Semantic | "How is the product used?" | `action-primary-bg` | Features + components | Primitives, other semantics (sparingly) |
| Component | "What does this component need?" | `button-primary-bg-hover` | Single component | Semantic only |

Rules:

1. Features never import primitives. A `#2563EB` or `blue-600` in a feature file is a lint error, not a style choice.
2. Semantic tokens are mode-agnostic: the same name resolves differently in light/dark themes. Features never query the mode.
3. Component tokens exist to make one component's overridable surface stable. If nothing overrides a component token, delete it and consume the semantic directly.
4. Cycles are forbidden: primitive → semantic → component, in that direction only.

## 2. Naming grammar

```
[tier-namespace]-[concept]-[role]-[state|-variant]
```

- Tier namespace: `color`, `font`, `space`, `radius`, `shadow`, `z`, `motion`.
- Concept: what object (for component tier: the component name, kebab-case).
- Role: function within the object (`bg`, `text`, `border`, `size`, `duration`).
- State/variant: optional suffix (`hover`, `focus`, `disabled`, `error`, `lg`).

Examples in ascending specificity:

```
color-blue-600            → primitive
action-primary-bg         → semantic
button-primary-bg-hover   → component
```

Forbidden patterns: value-based names (`space-17px`, `size-40`), context-free words (`token-1`, `new-blue`), and role-in-name duplication (`button-bg-color-bg`).

## 3. Example token JSON (complete, fictional "Ledgerly" product)

```json
{
  "primitive": {
    "color": {
      "gray": {
        "50": "#fafafa", "100": "#f4f4f5", "200": "#e4e4e7",
        "300": "#d4d4d8", "400": "#a1a1aa", "500": "#71717a",
        "600": "#52525b", "700": "#3f3f46", "800": "#27272a",
        "900": "#18181b", "950": "#0a0a0a"
      },
      "blue": {
        "50": "#eff6ff", "100": "#dbeafe", "200": "#bfdbfe",
        "300": "#93c5fd", "400": "#60a5fa", "500": "#3b82f6",
        "600": "#2563eb", "700": "#1d4ed8", "800": "#1e40af",
        "900": "#1e3a8a"
      },
      "green": { "100": "#dcfce7", "500": "#22c55e", "600": "#16a34a", "700": "#15803d" },
      "amber": { "100": "#fef3c7", "500": "#f59e0b", "600": "#d97706", "700": "#b45309" },
      "red":   { "100": "#fee2e2", "500": "#ef4444", "600": "#dc2626", "700": "#b91c1c" }
    },
    "font": {
      "size": { "100": "0.75rem", "200": "0.875rem", "300": "1rem", "400": "1.25rem", "500": "1.5rem", "600": "2rem", "700": "2.5rem" },
      "lineHeight": { "tight": "1.15", "snug": "1.3", "normal": "1.5", "relaxed": "1.65" },
      "weight": { "regular": "400", "medium": "500", "bold": "700" }
    },
    "space": { "1": "0.25rem", "2": "0.5rem", "3": "0.75rem", "4": "1rem", "6": "1.5rem", "8": "2rem", "12": "3rem", "16": "4rem" },
    "radius": { "sm": "4px", "md": "8px", "lg": "12px", "full": "9999px" },
    "motion": { "duration-fast": "150ms", "duration-base": "250ms", "ease-out": "cubic-bezier(0, 0, 0.2, 1)" }
  },
  "semantic": {
    "color": {
      "text": { "primary": "{color.gray.900}", "secondary": "{color.gray.600}", "inverse": "{color.gray.50}" },
      "bg": { "page": "{color.gray.50}", "surface": "#ffffff", "surface-raised": "#ffffff" },
      "border": { "subtle": "{color.gray.200}", "strong": "{color.gray.400}" },
      "action": { "primary-bg": "{color.blue.600}", "primary-bg-hover": "{color.blue.700}", "primary-text": "#ffffff", "secondary-bg": "{color.blue.50}" },
      "status": {
        "success-text": "{color.green.700}", "success-bg": "{color.green.100}",
        "warning-text": "{color.amber.700}", "warning-bg": "{color.amber.100}",
        "danger-text": "{color.red.700}", "danger-bg": "{color.red.100}"
      }
    },
    "space": { "intra": "{space.2}", "inter": "{space.4}", "section": "{space.12}" }
  },
  "component": {
    "button": {
      "primary-bg": "{action.primary-bg}",
      "primary-bg-hover": "{action.primary-bg-hover}",
      "primary-text": "{action.primary-text}",
      "radius": "{radius.md}",
      "padding-x": "{space.4}",
      "padding-y": "{space.2}",
      "font-size": "{font.size.300}"
    },
    "input": {
      "border": "{border.subtle}",
      "border-error": "{status.danger-text}",
      "bg": "{bg.surface}",
      "placeholder-text": "{text.secondary}"
    }
  }
}
```

Note the `{reference}` syntax — tokens resolve by reference, so dark mode only re-resolves the semantic tier.

## 4. Dark mode layering

1. Keep primitives untouched (both modes draw from the same pool).
2. Re-map semantics only: `bg.page` → `gray-950`, `bg.surface` → `gray-900`, `text.primary` → `gray-50` (never `#FFF`), `border.subtle` → `gray-800`, action/status text steps lighten 1–2 steps (`green.500` text instead of `green.700`).
3. Add mode-specific semantics if needed (`shadow.card` → `border.subtle` on dark) rather than letting components branch on mode.
4. Verify contrast per pair in both modes; a semantic that fails dark mode gets its dark alias moved to a different primitive step, not opacity tweaks.

## 5. Linting rules (enforce mechanically)

1. No hex/rgb color literals in feature or component source outside token definition files.
2. No px values for color-like concerns; spacing must use space tokens (exceptions: 1px borders, icon internal geometry).
3. No primitive token names in feature imports (allow-list: token definition files only).
4. Component tokens referenced only by their owning component (enforce by file path convention).
5. Semantic token renames require a deprecation alias for one minor release (see SKILL.md governance).

## 6. Migration procedure (hard-coded UI → tokens)

1. Snapshot the audit: list unique values (e.g. 14 grays in use).
2. Map each value to the nearest primitive (delta in RGB distance, pick closest).
3. Introduce semantics where 3+ components map to the same primitive for the same role.
4. Replace per screen, verifying visually with screenshots before/after — batch ≤1 screen per PR.
5. Delete replaced one-offs in the same release; leaving both paths alive doubles future drift.

## 7. Anti-patterns

1. **One tier only**: primitives consumed directly — every rebrand becomes a global find-and-replace.
2. **Value names** (`fs-40`): survives until the first redesign, then lies.
3. **Component tokens for everything**: alias explosion, zero flexibility gained.
4. **Mode branching in components** (`if dark`: …): mode belongs in semantic resolution only.
5. **Opacity hacks for contrast** (`rgba(text, 0.6)`): hides the real value, breaks computed-contrast auditing.
6. **Copy-paste token files per app**: one source of truth, distribution via package import.

## 8. Token package versioning

1. Tokens ship as their own package (`@ledgerly/tokens`) consumed by system components directly and by feature code through the build pipeline (CSS custom properties or TS constants).
2. Bump rules: adding a primitive = minor; adding a semantic alias = minor; changing a semantic mapping or removing a token = major (visible change or breakage).
3. Export formats (JSON source → generated CSS/TS) are never hand-synced; a mismatch between formats is a build bug, not a design decision.
4. Deprecation aliases live in the package for one minor cycle, emitting a build-time warning with the replacement name.

## 9. Other namespaces (radius, z, motion, shadow)

1. `radius`: 3–4 steps only (sm/md/lg/full); components pick, never recompute.
2. `z`: semantic layers (`z-base`, `z-raised`, `z-dropdown`, `z-modal`, `z-toast`) with explicit integer values; raw `z-index: 9999` is a lint error.
3. `motion`: durations and named easings from interaction-design budgets; components reference `motion.duration-base`, never raw ms.
4. `shadow`: 2–3 elevation levels, defined per mode (dark mode swaps shadows for borders per SKILL.md).

## 10. Change checklist (proposing a token change)

- [ ] Use case documented with ≥1 real screen affected
- [ ] Tier checked: primitive addition? semantic alias? component-only?
- [ ] Both modes resolved and contrast-verified
- [ ] Naming grammar pass: tier-namespace-concept-role-state
- [ ] Deprecation plan for any replaced token (one minor cycle)
- [ ] Changelog entry drafted (semver impact stated)
