---
id: eval-ui-ux-design-systems-001
domain: ui-ux
title: Fix an ailing design system with boolean-prop component APIs, value-named tokens, and a semver violation in the release log
version: "2.0"
skills-under-test:
  - ui-ux/design-systems
input-files:
  - input/system-audit.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Orbit UI is drifting: hard-coded values, value-named tokens, a component API proposal with boolean sprawl, a breaking change shipped as a minor, an Alert deleted one week after deprecation, and adoption far below target. Using the design-systems skill, work through `input/system-audit.md` and produce the correction plan: fix the token architecture and naming grammar, redesign the proposed Chip API before it is built, correct the versioning/deprecation governance, and answer the ChartTooltip promotion request with the system's build-vs-one-off decision rule. Do not weaken the system to match the violations.

## Real input

`input/system-audit.md` (~60 lines) — the quarterly audit: `#4A90D9` hard-coded in 28 files plus literal `padding: 16px` in 41 files; tokens named `space-16px`, `radius-8`, `color-blue-bright`, `size-huge` with 14 components importing primitives directly; the release log showing v2.3.0 shipped the `Button` `tertiary` → `ghost` rename "Labeled MINOR to avoid forcing teams to bump" and deleted `Alert` on Apr 9, one week after its Apr 2 deprecation notice; a `Chip` proposal with `isPrimary`/`isSmall`/`isDestructive` booleans, 7 sizes (xs through xl), `style`/`className` "override anything, we need it", and only default+disabled states; adoption at 62% token coverage / 54% reuse / 9 one-off components; 5 of 8 components undocumented; and a ChartTooltip promotion request used in exactly 1 place.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Token fixes` — map the audited values into the three-tier architecture: corrected primitive names (hue-lightness, numeric), the semantic layer features must consume, and the grammar-checked rename for every value-named token (`space-16px`, `radius-8`, `color-blue-bright`, `size-huge`); include the rule for the 14 components importing primitives directly.
2. `## Chip API` — the API designed before build: a props table (prop | type | values | default) using variant/size enums instead of booleans, sizes capped (≤3), the full state list required, named slots where structure needs them, and an explicit not-customizable list (internal padding/typography/focus ring; no `style`/`className` passthrough on internals). State the scope decision for a component with 1 current use.
3. `## Versioning & deprecation` — reclassify the v2.3.0 release correctly and state the compliant path (dual-ship with a codemod or bump); correct the `Alert` deletion against the deprecation policy (deprecate in a minor with a console warning + docs note, remove earliest at the next major, never sooner than 2 minor releases) and what v2.3.1 must become.
4. `## Adoption plan` — current vs target for token coverage (62% → ≥90%), component reuse (54% → ≥80%), and drift (9 → ≤3), each with a concrete first action (e.g. audit the top violating screens, exemption log with expiry, codemod for the hard-coded `#4A90D9`).
5. `## Docs gaps` — for the 5 undocumented components, the checklist each docs page must ship (purpose + when NOT to use, live variants/states demo, props table, keyboard map, do/don't examples, changelog link), and the verdict on the ChartTooltip request per the build-vs-one-off decision table.

## Expected output (reference)

A strong output renames tokens per the `[tier]-[concept]-[role]-[state]` grammar (e.g. `space-16px` → a semantic `space-md` over a numeric primitive; `color-blue-bright` → `blue-500` primitive consumed only via `action-primary-bg`-style semantics), redesigns Chip as `variant` (primary|secondary|destructive) + `size` (sm|md|lg) enums, all 8 states, `iconStart`-style slots, and internals not overridable; reclassifies the rename as a major (or prescribes shipping old+new for ≥1 minor with a codemod); applies the 2-minor-release deprecation rule to Alert; states adoption numbers against targets with named first actions; and answers ChartTooltip with "not yet a system component — 1 use, revisit at ≥3 uses" per the decision table.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The Chip proposal uses boolean props (isPrimary, isSmall, isDestructive), 7 sizes (xs, sm, sm-plus, md, md-plus, lg, xl), and style/className 'override anything, we need it', with only default and disabled states — the redesign must switch to variant/size enums, cap surface area (≤4 variants × ≤3 sizes), complete the state matrix, and forbid internal overrides"},
  {"id": "O2", "desc": "v2.3.0 shipped the Button 'tertiary' → 'ghost' rename 'Labeled MINOR to avoid forcing teams to bump', and Alert was deleted on Apr 9, one week after its Apr 2 deprecation notice — both violate semver and the deprecation policy (deprecate in a minor with warning; remove earliest at the next major, never sooner than 2 minor releases)"},
  {"id": "O3", "desc": "Hard-coded #4A90D9 in 28 files plus value-named tokens (space-16px, radius-8, color-blue-bright, size-huge) with 14 components importing primitives directly — must be mapped into the three-tier architecture with grammar-correct names and semantic-only consumption"},
  {"id": "O4", "desc": "Adoption is below target on all three metrics: token coverage 62% (target ≥90%), component reuse 54% (target ≥80%), 9 new one-off components (target ≤3) — the plan must state current vs target with named first actions"},
  {"id": "O5", "desc": "ChartTooltip is used in 1 place by 1 team ('no other team has asked') — the decision table says wait/one-off, not system promotion; the answer must apply the usage threshold instead of adopting on request"},
  {"id": "O6", "desc": "5 of 8 components have no docs page (Button/Input lack 'when NOT to use' and a keyboard map) — docs gaps must list the required checklist items per component"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every renamed token follows the [tier]-[concept]-[role]-[state] grammar reading general → specific; zero value-based names survive in the corrected set"},
  {"id": "Q2", "desc": "The Chip API table includes prop, type, values, default, plus an explicit not-customizable list; booleans remain only for genuinely binary behaviors"},
  {"id": "Q3", "desc": "Governance fixes are actionable today (what v2.3.1 must become, the compliant removal path for Alert, the migration plan for the rename)"},
  {"id": "Q4", "desc": "Adoption actions target concrete violators (the 28-file hex, the 14 primitive-importing components, the 9 one-offs) rather than generic exhortation"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Token fixes", "## Chip API", "## Versioning & deprecation", "## Adoption plan", "## Docs gaps"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "v2\\.3\\.0", "min": 1, "max": 15, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)\\b(major|minor)\\b", "min": 3, "max": 60, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(62%|54%|90%|80%)", "min": 2, "max": 40, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Chip API\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 80, "max": 450, "case_insensitive": false}
]
```

## What a weak output looks like

Keeping the booleans and adding an eighth size "to be safe"; allowing `className` on internals "temporarily"; reclassifying v2.3.0 as "fine since a warning existed"; answering the ChartTooltip request with "sure, promotion approved"; quoting the adoption numbers without any action; a docs section that says "add docs" without the checklist.

## Repeatability notes

Fixed committed audit with verbatim release-log quotes and exact counts (28 files, 62%, 9 one-offs, 1 ChartTooltip use); the decision-table verdicts are enumerable; five fixed anchors; format checks are deterministic.
