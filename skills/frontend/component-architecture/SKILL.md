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
  version: "1.1.0"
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

1. **Measure before splitting.** Extract the component's props list and
   state the measured numbers explicitly — count them, never estimate:
   boolean count, drilling depth (each hop where a prop is forwarded
   unused). Splitting
   triggers: > 200 lines including JSX, ≥ 5 booleans in props, ≥ 3 levels of
   prop drilling to reach a leaf, or `useEffect` count > 2 with unrelated
   concerns.
2. **Split along state boundaries, not visual ones.** A split is justified when
   the child can own its own state or receive fewer props than the parent
   passes today. Do not split purely for file size.
3. **Replace boolean-prop explosions with variants.** If you find
   `<Button primary large loading outline />`, switch to a discriminated
   variant API (see code pattern). Shape rules: one discriminant field
   named `variant` (the naming the pattern below uses); every arm carries
   literal-type fields or
   slots — never standalone booleans, which recreate the explosion inside
   the union; at most one boolean may remain on the whole component, only
   with a stated reason. In the deliverable, present the new props surface
   as a concrete TypeScript union sketch in a code fence — the pattern's
   shape instantiated with this component's real arms and fields. Prose
   descriptions ("a variant union with three arms") do not count: a
   reviewer must be able to paste the sketch into the component and
   compile it.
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
   static, append-only lists where items never change identity. When a QA
   report describes state leaking across rows after a drag-reorder, name
   it explicitly as the bug the stable-ID key fix removes — the connection
   from fix to reported symptom is part of the deliverable.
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
- The split assessment's measured numbers match the source; every proposed
  split names the concrete state the child owns or the props it drops.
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
