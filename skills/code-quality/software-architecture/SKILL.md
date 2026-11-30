---
name: software-architecture
description: >-
  Evaluates and documents software architecture: module boundaries,
  dependency direction, coupling and cohesion assessment, architecture
  decision records (ADR format), fitness functions, and when abstraction
  pays off. Use when reviewing system design, splitting modules, choosing an
  architecture style, or documenting architecture decisions.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: architecture, adr, coupling, fitness-functions, boundaries
  related: refactoring, design-patterns, clean-code, technical-debt, dependency-analysis
---

# Architecture Evaluation

Evaluates whether a system's structure will carry the next year of change:
boundaries that match the domain, dependencies pointing the right way,
coupling kept low where change is frequent — with the decisions recorded.
Style trade-offs (layered / hexagonal / event-driven / modular monolith)
live in references/architecture-patterns.md.

## When to use

- Reviewing a design or architecture before implementation.
- Splitting a monolith, extracting a module or service, or choosing a
  style.
- Recurring cross-module breakage or "everything depends on everything".
- Asked for an ADR, fitness functions, or an architecture evaluation.

## When not to use

- Local code-quality issues inside one module — use `clean-code` or
  `refactoring`.
- Picking a class-level pattern — use `design-patterns`.
- Runtime debugging — use `debugging-methodology`.

## Prerequisites

- A module/dependency view of the system (diagram, import graph, or package
  list) generated from code.
- Known change drivers: which areas change most, team layout, scaling needs.
- Standards: ../../../standards/engineering-standards.md; style matrix:
  references/architecture-patterns.md.

## Procedure

1. **Map modules and real dependencies.** Generate the import/package
   graph with static analysis — not from memory or slides. Annotate each
   module as domain logic, infrastructure, or interface/adapter.
2. **Check dependency direction.** Dependencies point toward stability:
   UI/adapters → application → domain; the domain imports nothing external.
   Infrastructure implementing a domain interface is the only legal inward
   inversion. The violation list is your finding list.
3. **Assess coupling and cohesion per module:**
   - *Cohesion*: do its contents change together for the same reason? A
     module with 3+ unrelated change reasons should be split.
   - *Coupling*: count cross-module calls; high fan-out from a core module
     means it drags everything when it changes. A module touching >= 8
     others needs a boundary review.
4. **Evaluate boundaries against change history.** Look at the last 3-6
   months: features that repeatedly touch 5+ modules indicate the boundary
   is drawn wrong; propose re-cutting along those feature seams.
5. **Choose or confirm the style** using the decision matrix in
   references/architecture-patterns.md (layered / hexagonal / event-driven
   / modular monolith). Style follows team size, domain complexity, and
   change frequency — not fashion.
6. **Record decisions as ADRs**, one per significant decision, in the
   format below. ADRs are immutable: supersede, never edit. Write an ADR
   only when the decision is hard to reverse, surprising without context,
   and a real trade-off — an ADR can be one paragraph [relevance test
   re-expressed from mattpocock/skills ADR-FORMAT, MIT]. Assess cohesion
   with the deletion test: if a module could be deleted and re-derived
   trivially from its callers, it is a layer, not a domain [re-expressed
   from mattpocock/skills codebase-design, MIT].
7. **Define fitness functions.** Automated checks that keep decisions true:
   - Dependency rule: an import linter forbids `domain → infrastructure`
     imports, CI-blocking.
   - Size budgets: per-module LOC/file-count maxima with growth alerts.
   - Contract tests between modules that must stay decoupled.
8. **Gate abstraction on the rule of three.** Introduce an abstraction on
   the third occurrence of a shape, not the first; until then duplication
   is cheaper than the wrong abstraction.

### ADR format (micro-example)

```
# ADR-004: Payments as a separate module
## Status     accepted (2025-01-15)
## Context    Checkout changes weekly; payments changes rarely and must
              be auditable.
## Decision   Extract `payments` module; other modules depend on its
              public interface only; it imports no product modules.
## Consequences  +: independent release cadence, audit trail
                 -: contract tests required, some data duplication
## Rejected   Keeping payments inside checkout (audit risk, coupling)
```

## Decision guidance

| Signal observed                             | Move to consider                        |
|---------------------------------------------|-----------------------------------------|
| Domain logic imports framework/DB types     | Hexagonal ports; invert the dependency  |
| Every feature touches 5+ modules            | Re-cut boundaries along feature seams   |
| Module needs 3+ change reasons              | Split by responsibility                 |
| Many external integrations expected         | Hexagonal or event-driven edges         |
| Small team, unclear domain                  | Modular monolith first; extract later   |
| Async workflows, audit trails, fan-out      | Event-driven for those flows only       |
| "We might need plugins someday"             | Rule of three: wait for the third case  |

## Verification

- Dependency graph drawn from code, with violations listed and dispositioned.
- Every accepted deviation from the dependency rule has a superseding ADR.
- At least one fitness function runs in CI for each claimed invariant.
- An ADR exists for every structural decision made here, each naming
  rejected alternatives.

## Failure handling

- Boundary change too big to land at once: stage it — define target
  interfaces (ports), insert adapters, migrate module by module
  (expand-contract; see `refactoring`).
- Team disagrees on style: run the decision matrix on real data (team size,
  change frequency); if still split, choose the reversible option (modular
  monolith over microservices) and write the ADR.
- Fitness functions fail across legacy code: baseline current violations in
  a lint-baseline file and ratchet — no new violations allowed.

## Limitations

- Structure visible in code is not the whole architecture: data flows,
  team boundaries (Conway's law), and operational constraints also decide —
  name them in the ADRs.
- Fitness functions enforce only what they can measure; human review is
  still required.
- Early-stage products churn; prefer reversible structures and re-evaluate
  quarterly.

## Completion criteria

- Dependency map produced; direction violations listed with a disposition
  each.
- Coupling/cohesion assessment recorded for at least the top offenders,
  each with a plan.
- ADRs written for decisions taken; none silently edited.
- Fitness functions running in CI for the invariants claimed.
- Abstractions added only where the rule-of-three threshold was met, or a
  written exception exists.

## References

- references/architecture-patterns.md
- ../../../standards/engineering-standards.md
