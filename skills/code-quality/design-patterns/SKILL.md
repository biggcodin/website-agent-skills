---
name: design-patterns
description: >-
  Selects design patterns by matching the problem shape to pattern intent:
  creation (factory, builder), structural (adapter, decorator, facade), and
  behavioral (strategy, observer, state), each with misuse warnings, plus an
  anti-pattern list. Use when choosing a pattern, simplifying object
  construction, or decoupling components.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: design-patterns, factory, strategy, decoupling
  related: software-architecture, refactoring, clean-code, technical-debt, code-review
---

# Design Pattern Selection

Applies design patterns as named solutions to named problems: identify the
problem shape first, then match the pattern whose intent fits — and know
when the pattern is a misfit, because every pattern becomes an anti-pattern
in the wrong place.

## When to use

- Object construction is sprawling or needs many configuration variants.
- Two subsystems must cooperate despite incompatible interfaces.
- Behavior must vary per type or strategy without if-chains.
- Reviewing whether an existing pattern earns its complexity.

## When not to use

- The problem is architectural (module boundaries, dependency direction) —
  use `software-architecture`.
- Duplication is the issue — mechanical moves from `refactoring` may
  suffice without any pattern.
- "We might need flexibility later" — patterns are paid for now; wait for
  the third concrete case.

## Prerequisites

- The problem stated as a shape (creation, translation, varying behavior,
  event broadcast, state machine), not as "we should use X".
- Standards: ../../../standards/engineering-standards.md.

## Procedure

1. **State the problem shape in one sentence** without pattern vocabulary:
   "we build 6 variants of a report object from overlapping optional
   parts", "we call a vendor SDK whose interface will change".
2. **Match intent against the catalog** (tables below) — pick by intent,
   not by familiarity.
3. **Check the misuse warning** for the chosen pattern; each has a
   characteristic failure mode.
4. **Implement the minimal version** — the smallest structure that solves
   the stated shape. One interface, one factory; no registries or
   builders-of-builders.
5. **Name things after the domain**, keeping pattern vocabulary in the
   docs: `InvoiceBuilder`, `PaymentGatewayAdapter` — intent documented in
   a docstring, not broadcast in every class name.
6. **Record the decision** in an ADR or module docstring: shape → pattern
   → alternative rejected (ADR format in `software-architecture`).
7. **Re-check when the second variant arrives.** If the pattern's
   structure does not absorb the second real variant cleanly, the shape
   was wrong — refactor out (`refactoring`); do not patch the pattern.

### Creation patterns

| Pattern             | Use when                                                   | Misuse warning                                          |
|---------------------|-------------------------------------------------------------|---------------------------------------------------------|
| Factory (method)    | Which concrete class to build is decided by type/config     | A factory that just forwards to `new` with no decision inside is noise |
| Builder             | Many optional parts; same assembly, different result; immutable output | Builders for 2-field objects; the telescoping constructor was fine |
| (Avoid Singleton)   | —                                                            | Global mutable state, hidden dependencies, broken test isolation; prefer dependency injection |

### Structural patterns

| Pattern   | Use when                                              | Misuse warning                                          |
|-----------|-------------------------------------------------------|---------------------------------------------------------|
| Adapter   | Existing interface cannot change; must fit ours       | Stacking adapters on adapters — redesign instead        |
| Decorator | Add responsibilities dynamically, layered/composable  | Core behavior hidden under five wrapping layers         |
| Facade    | Subsystem legitimately complex; callers need one door | Facade becomes a god object swallowing the subsystem    |

### Behavioral patterns

| Pattern  | Use when                                              | Misuse warning                                          |
|----------|-------------------------------------------------------|---------------------------------------------------------|
| Strategy | One behavior with interchangeable algorithms, runtime-selected | Strategy for a single implementation "for flexibility" |
| Observer | Many dependents react to state changes; dependents unknown at publish time | Event spaghetti: untraceable implicit call chains; cap subscribers per event |
| State    | Behavior changes by internal state; transitions explicit | State machine for 2 booleans — plain conditions are simpler |

## Decision guidance

| Problem shape                                       | Pattern                        |
|-----------------------------------------------------|--------------------------------|
| Construct object from overlapping option sets       | Builder                        |
| Type/config decides which class to instantiate      | Factory method                 |
| Vendor/third-party interface must fit ours          | Adapter                        |
| Wrap behavior in stackable layers                   | Decorator                      |
| Hide N subsystem classes behind one door            | Facade                         |
| Algorithm swaps per request or tenant               | Strategy                       |
| Notify unknown dependents of changes                | Observer                       |
| Behavior follows an explicit lifecycle              | State                          |
| "It's global config, everyone needs it"             | DI + single owner — NOT Singleton |

## Anti-patterns (pattern-shaped code smells)

- **Singleton as default:** hidden coupling, test pollution, reset orders.
  Allowed only for genuinely stateless registries — and still prefer DI.
- **Premature abstraction:** one interface, one implementation, zero
  variations in sight — indirection with no payoff.
- **God object:** a Builder/Facade/Manager accumulating every
  responsibility — check cohesion (`software-architecture`).
- **Anemic domain model + "Manager" classes:** data bags plus procedural
  managers — push behavior back onto the data it belongs to.
- **Pattern-driven naming:** abstract-proxy-factory stacking is a design
  confession, not a design.

## Verification

- The problem shape is documented before/with the pattern (docstring, ADR).
- Each pattern class has >= 1 test exercising its actual purpose (builder
  builds variants; adapter translates; strategy selects).
- No pattern exists with a single implementation and no second on the
  horizon.
- Removing the pattern would require touching every caller (it leaks) —
  that is a finding.

## Failure handling

- Chosen pattern does not absorb the second variant: refactor back to
  duplication, then re-derive the shape — the wrong abstraction costs more
  than extra code.
- Observer chains untraceable: cap depth, namespace events, or replace
  with explicit orchestration on critical paths.
- Singleton must stay (framework constraint): wrap behind an interface for
  tests and document the reset procedure.

## Limitations

- This catalog covers the six highest-yield patterns; the full canon
  (Flyweight, Proxy, Mediator, Visitor, ...) follows the same method:
  shape first.
- Pattern benefit shows over time as variants arrive; re-evaluate after
  the second and third real case.

## Completion criteria

- Pattern chosen by a documented shape → intent match, misuse warning
  checked.
- Minimal implementation, domain-first naming, decision recorded.
- No anti-pattern from the list introduced or tolerated in touched code.

## References

- ../../../standards/engineering-standards.md
