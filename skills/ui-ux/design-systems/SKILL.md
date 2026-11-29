---
name: design-systems
description: >-
  Designs and governs design systems: three-tier token architecture
  (primitive to semantic to component), component API design with props,
  variants, and states, contribution and governance flow, versioning and
  deprecation policy, and documentation requirements. Use when scaling UI
  consistency across a product, defining token layers, designing component
  APIs before build, setting up contribution rules, or auditing how much of
  the product actually consumes the system.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: design-systems, tokens, component-api, governance, contribution, documentation
  related: color-systems, typography-systems, interaction-design
---

# Design Systems

This skill defines the architecture, API contracts, and governance of a design system: a three-tier token model with naming grammar, a component API design method (props, variants, states), a contribution flow with versioning and deprecation rules, and the documentation each component must ship with. It converts consistency from intention into enforced structure. Source values come from color-systems and typography-systems; behavioral specs come from interaction-design.

## When to use

- Multiple teams/screens drift apart: same component rebuilt differently, colors hard-coded.
- Starting a system: token layers and component API conventions must exist before the first component.
- Adding or changing a component: the contribution flow defines how.
- Auditing adoption: measuring how much of the product consumes the system.
- Trigger keywords: design tokens, primitive, semantic, component token, component API, variants, governance, contribution, versioning, deprecation, adoption.

## When not to use

- Producing the raw color/type values themselves — color-systems and typography-systems.
- Specifying a single component's interaction behavior — interaction-design.
- One-off pages (campaigns, landing experiments) that intentionally sit outside the system — that is landing-page-design territory; exempt them explicitly rather than weakening the system.

## Prerequisites

- Tokens from color-systems and typography-systems (or placeholders agreed).
- Inventory of existing UI: components in use, duplication count, hard-coded values.
- A package/versioning home (npm-style registry or monorepo package) and a changelog location.
- Named roles: 1–2 maintainers with merge rights, and a contribution channel (PRs to the system repo).

## Procedure

1. **Fix the token architecture to three tiers** (deep dive with JSON: [references/token-architecture.md](references/token-architecture.md)):
   - **Primitive** (`blue-600`, `font-size-200`): raw values, zero opinion, never imported by features.
   - **Semantic** (`bg-surface`, `text-primary`, `space-md`): meaning-based, the ONLY tier features may consume.
   - **Component** (`button-bg-primary`, `input-border-error`): optional tier aliasing semantics for one component; introduce only when a component needs stable, individually overridable values.
2. **Enforce the naming grammar**: `[tier]-[concept]-[role]-[state]` reading left to right from general to specific, e.g. `button-bg-hover`, `text-label-disabled`. Ban value names (`token-40px`) — they break on the first redesign.
3. **Design each component API before build**, in this order: (a) list variants (size, emphasis, layout); (b) list states (default/hover/focus/active/disabled/loading/error) — from interaction-design's state matrix; (c) define props: one prop per meaningful axis, booleans only for binary behaviors, `variant="primary|secondary|ghost"` over `isPrimary`; (d) decide what is NOT customizable — an API that takes `style`/`className` overrides for internals is a defect; expose content slots instead.
4. **Cap component surface area**: a component ships when it covers the top 80% of use cases (usually ≤4 variants × ≤3 sizes). Requests beyond that become new components or composition, not prop sprawl.
5. **Set the contribution flow**: proposal (issue with use case + screenshot) → review (maintainer, 5 business-day SLA, decision: adopt/extend/reject-with-reason) → build (against API checklist) → document (docs checklist below) → release (semver) → migrate (codemod or deprecation window).
6. **Version with semver and govern breaks**: patch = fixes invisible to consumers; minor = additive props/variants; major = prop rename/removal or token semantic change. Deprecation policy: mark deprecated in one minor release with a console warning and docs note, remove earliest at the next major, never sooner than 2 minor releases.
7. **Write the docs each component must ship**: 1-page doc with (a) purpose and when NOT to use it, (b) live variants/states demo, (c) props table, (d) accessibility notes (keyboard map, aria, focus behavior), (e) do/don't examples. A component without docs does not count as released.
8. **Measure adoption quarterly**: token coverage (% of UI values from semantic tokens — target ≥90%), component reuse (system component vs custom rebuilds — target ≥80% of instances), drift count (new one-off components created per quarter — target ≤3 with written justification).
9. **Run the consistency audit** on one screen per quarter: grep for hard-coded px/hex values outside token files; anything found becomes either a bug fix or a token request.

### Example component API — Button

| Prop | Type | Values | Default |
|---|---|---|---|
| `variant` | enum | primary, secondary, ghost, danger | primary |
| `size` | enum | sm, md, lg | md |
| `iconStart` | slot | — | — |
| `loading` | boolean | — | false |
| `disabled` | boolean | — | false |

Not customizable: internal padding, typography, focus ring (token-driven only); content passes through children. The API covers 2 sizes × 4 variants × 8 states from interaction-design's matrix — that matrix, not new props, defines behavior.

### Docs page checklist (per component)

- [ ] Purpose + explicit "when NOT to use" section
- [ ] Live demo: all variants × states reachable
- [ ] Props table with types and defaults
- [ ] Keyboard map: focus order, Enter/Space behavior, Escape handling
- [ ] Do/don't examples (≥1 each, with screenshots)
- [ ] Changelog link and last-reviewed date

## Decision guidance

| Situation | Build system component | Allow one-off | Why |
|---|---|---|---|
| Used in ≥3 places | Yes | No | Reuse threshold met |
| Used in 2 places, same team | Wait | Yes, flagged | Value not proven |
| Used in 2 places, different teams | Yes | No | Cross-team consistency driver |
| One-off campaign/landing | No | Yes, exempted | Deliberately outside system |
| Wrapper around platform primitive | Yes, thin | No | Encapsulates future change |

| API design question | Rule |
|---|---|
| Boolean vs variant prop | Variant enum when >2 possible values |
| `style`/`className` passthrough | Forbid on internals; allow on root wrapper only |
| Children vs named slots | Children for content, named slots for structure (`iconStart`) |
| Default variant | The one covering the most common use (usually `primary`, size `md`) |
| Controlled vs uncontrolled | Support controlled; uncontrolled optional for simple inputs |

## Verification

- Feature code contains zero primitive-token or raw-value color/spacing references (grep-audited).
- Every released component has the 5-part doc page and a filled state matrix.
- Changelog shows semver discipline; no breaking change shipped as minor.
- No component consumes another component's component-tier tokens directly.
- Adoption metrics computed for the last quarter against the targets in step 8.

## Failure handling

- Teams bypass the system under deadline: allow an explicit, logged exemption with expiry date (≤1 quarter); unauthorized bypass is reverted, not retro-adopted.
- Proposal volume outruns maintainers: batch-review weekly; auto-adopt pattern proposals that match ≥3 logged use cases.
- Breaking change unavoidable mid-quarter: ship new alongside old for ≥1 minor release with a codemod, then remove.
- Adoption stalls: audit the top 5 violating screens personally; usually causes are missing variants or docs gaps — fix the system, not the teams.

## Limitations

- Three token tiers fit products up to ~50 screens; beyond that add domain namespacing (`chart-`, `editor-`) before adding tiers.
- Semver on visual change is inherently judgment-based; pair majors with visual regression baselines.
- Multi-platform systems (web + native) share semantic tokens but need platform-specific component tiers — do not force one API cross-platform.

## Completion criteria

- Token architecture (3 tiers, naming grammar) documented and linted in code.
- Component API checklist, contribution flow, and deprecation policy published.
- All current components have docs pages and state matrices.
- First adoption audit completed with baseline numbers recorded.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) and [../../../standards/engineering-standards.md](../../../standards/engineering-standards.md) for shared code and review conventions.
