# Architecture Patterns — Decision Matrix

Companion reference for the `software-architecture` skill (see ../SKILL.md).
Covers four common styles: **layered**, **hexagonal** (ports & adapters),
**event-driven**, and **modular monolith**. Choose by measured constraints,
not fashion; revisit when constraints change.

## The four styles in one paragraph each

**Layered.** Code is organized in horizontal layers (presentation →
application → domain → persistence); each layer calls only the layer below.
Simple, familiar, fast to start. Risk: layers become pass-through tunnels
and business logic leaks sideways into "helpers".

**Hexagonal (ports & adapters).** The domain sits at the center and defines
ports (interfaces); infrastructure implements them as adapters; all
dependencies point inward. Highest testability and framework independence;
costs more interfaces and mapping boilerplate.

**Event-driven.** Components communicate by producing and consuming events
through a broker. Excellent decoupling, natural audit trails, great for
async workflows; costs eventual consistency, harder debugging, and broker
operations.

**Modular monolith.** One deployable, internally split into modules with
enforced boundaries — each module owns its data and exposes an interface.
Cheapest operational model with real boundary discipline; the pragmatic
default for most teams.

## Decision matrix

Score each dimension 1 (poor fit) to 5 (strong fit) for your context; the
highest total usually wins, but check the "deal-breaker risk" row first.

| Dimension                                | Layered | Hexagonal | Event-driven | Modular monolith |
|------------------------------------------|---------|-----------|--------------|------------------|
| Team size <= 5                           | 5       | 3         | 2            | 5                |
| Team >= 15 or many teams                 | 3       | 4         | 4            | 4                |
| Simple / CRUD-heavy domain               | 5       | 2         | 2            | 5                |
| Complex domain rules                     | 3       | 5         | 3            | 4                |
| High integration surface (external systems) | 2    | 5         | 4            | 3                |
| Rapid, unpredictable change              | 2       | 4         | 3            | 4                |
| Testability priority                     | 3       | 5         | 3            | 4                |
| Ops budget (run brokers/queues)          | 5       | 4         | 1            | 5                |
| Strong consistency requirement           | 5       | 5         | 1            | 5                |
| Expected later service extraction        | 2       | 4         | 4            | 5                |
| **Deal-breaker risk**                    | logic leaks to helpers; DB-coupled "domain" | boilerplate tax on small apps | consistency bugs; opaque flows | boundary erosion without enforcement |

## Trade-offs detail

### Layered

- **Trade-offs:** lowest learning cost; easy to reason about; but vertical
  features touch every layer, and the domain ends up depending on
  infrastructure unless policed.
- **Choose when:** small team, CRUD-heavy product, short horizon, or as a
  stepping stone toward better structure.
- **Guardrails:** forbid domain→infrastructure imports (fitness function);
  cap "helper" module growth.

### Hexagonal (ports & adapters)

- **Trade-offs:** domain testable without DB/framework; vendor swaps become
  adapter tasks; but more interfaces, mapping boilerplate, and onboarding
  overhead.
- **Choose when:** domain complexity is the product; many integrations;
  framework or vendor churn expected.
- **Guardrails:** ports owned by the domain; adapters thin; no business
  logic in adapters.

### Event-driven

- **Trade-offs:** producers and consumers evolve independently; natural
  audit log and replay; but eventual consistency everywhere, debugging
  without a call stack, schema-evolution discipline required, and the
  broker becomes a critical dependency.
- **Choose when:** workflows are naturally async; fan-out notifications;
  cross-system integration; audit requirements.
- **Guardrails:** events are facts (past tense), versioned schemas,
  dead-letter queues, idempotent consumers. Use for specific flows — never
  event-ify the consistency-critical core.

### Modular monolith

- **Trade-offs:** one deployable (simple ops, easy debugging, ACID
  transactions) with real modular boundaries enabling later extraction; but
  boundaries erode without enforcement tools, and module ownership must be
  explicit.
- **Choose when:** the default for product teams without hard scaling or
  autonomy needs — especially before the domain is stable.
- **Guardrails:** per-module import rules (lint-enforced), each module owns
  its tables, one public API per module.

## Migration paths

- **Layered → modular monolith:** cut modules along feature seams (from
  change history), enforce imports, move data ownership per module.
- **Layered → hexagonal:** define ports for the most painful infrastructure
  dependencies first; adapt gradually (strangler pattern).
- **Modular monolith → services / event-driven:** extract the one module
  with the clearest boundary and worst scaling profile first; add events
  where the extracted module must notify the core.
- **Any → event-driven:** start with one async flow (notifications,
  audit); do not begin with the transactional core.

## Common failure modes

- **Layer tunneling:** every layer forwards calls unchanged — collapse
  layers or re-cut vertically.
- **Hexagonal ceremony:** ports for everything on a CRUD app — pay
  abstraction only where change is real.
- **Event soup:** everything is an event; nobody can trace an order's
  lifecycle — keep a command/query spine for core flows.
- **Module erosion:** "just this once" cross-imports accumulate — enforce
  with lint rules, not conventions.
- **Distributed monolith:** services extracted before boundaries were
  stable — they inherit the coupling, now over the network.
