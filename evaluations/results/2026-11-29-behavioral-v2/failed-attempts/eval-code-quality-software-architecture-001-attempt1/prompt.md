# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/software-architecture
```markdown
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
   format below. ADRs are immutable: supersede, never edit.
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

```

## Task
Evaluate the storefront platform's architecture using the software-
architecture skill, from the generated module map and the quarter's
change log. Produce: the dependency-direction violation list (each with
a disposition), a coupling/cohesion assessment of the top offenders with
their change reasons, one ADR in the skill's format for the headline
structural move, and the fitness functions that will keep the decisions
true in CI. Recommendations must be sized to a small team on a modular
monolith — no microservices advocacy.

## Input

### File: input/module-map.md
```
# Storefront platform — module map (generated from imports, 2026-01-31)

Generated with static analysis over the current main branch. Direct
import edges only; annotations follow the domain / infrastructure /
interface classification.

## Packages

- `domain/billing` — invoices, price calculation, refund policy
- `domain/catalog` — products, pricing rules
- `app/checkout` — checkout orchestration
- `app/fulfillment` — shipping, inventory reservation
- `infra/payments` — Stripe integration
- `infra/db` — SQLAlchemy session and repositories
- `infra/notifications` — email/SMS adapters, audit hooks
- `web` — HTTP handlers and admin

## Import edges (direct imports, from code)

- `domain/billing/invoice.py` → `stripe_sdk`, `sqlalchemy` (infra/db),
  `infra/payments.refunder`
- `domain/billing/refund_policy.py` → `infra/db.models`
- `domain/catalog` → nothing external (clean)
- `app/checkout` → domain/billing, domain/catalog, infra/db,
  infra/payments, infra/notifications, web.http (6 modules)
- `app/fulfillment` → domain/billing, domain/catalog, infra/db,
  infra/notifications, app/checkout (5 modules)
- `billing/reports.py` ← imported by: app/checkout, app/fulfillment,
  web.admin, web.api, infra/payments, jobs.nightly, jobs.taxexport,
  app/returns, support.tools (9 importers)
- `infra/notifications` → domain/billing, domain/catalog, app/checkout,
  app/fulfillment, web (reaches upward into app and interface layers)

## Notes

- No import linter is configured; the dependency rule (UI/adapters →
  application → domain, domain imports nothing external) is convention
  only and enforced by nobody.
- The `infra/notifications` package currently bundles three clearly
  separate concerns in one package: `templates/` (email content),
  `sms_gateway.py` (provider integration), `audit_hooks.py` (compliance
  event capture).

```

### File: input/quarter-change-log.md
```
# Quarter change log summary (2025-11 → 2026-01, from git history)

Each row lists the modules a feature had to touch to land.

| Feature                  | Modules touched                                                              |
|--------------------------|------------------------------------------------------------------------------|
| F1 promo codes (Nov)     | app/checkout, domain/billing, domain/catalog, infra/db, web, infra/notifications, jobs.nightly (7 modules) |
| F2 SMS provider swap (Nov)| infra/notifications (sms_gateway.py + templates/) (1 module, contained)     |
| F3 audit log export (Dec)| infra/notifications/audit_hooks.py, jobs, web.admin (3 modules)              |
| F4 tax table update (Dec)| domain/billing, infra/db, jobs.taxexport, web.admin, app/checkout (5 modules) |
| F5 guest checkout (Jan)  | app/checkout, domain/billing, domain/catalog, web, infra/db, app/fulfillment, infra/notifications, infra/payments (8 modules) |

## Observations from the team retro

- infra/notifications was touched by three features for three unrelated
  reasons: the SMS provider swap (F2), the audit export (F3), and guest
  checkout sends (F5).
- F1 and F5 each rippled through 5+ modules; F5 needed coordinated
  releases of checkout, billing, and notifications together.
- No feature in the quarter touched only one module except the SMS
  provider swap, which stayed inside infra/notifications.
- Two review threads proposed "extract a payments port so domain/billing
  stops importing stripe_sdk directly"; both stalled with no written
  decision (no ADR exists).

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Dependency violations` — each violating edge quoted from the
   map, why it breaks the direction rule (domain imports nothing
   external; infra must not reach into app/web), and a disposition
   (invert via port / fix now / superseding ADR if accepted).
2. `## Coupling and cohesion` — the top offenders: `billing/reports.py`
   (9 importers, ≥ 8 boundary-review threshold), `infra/notifications`
   (3 unrelated change reasons → split by responsibility), app/checkout
   fan-out; each with a concrete move or plan.
3. `## ADR-001 (payments port)` — the headline decision in the skill's
   exact format (Status / Context / Decision / Consequences with +
   and − / Rejected), proposing ports in domain/billing with
   infra/payments implementing them, staged via expand-contract.
4. `## Fitness functions` — for each claimed invariant, the CI check:
   an import linter rule forbidding `domain → infra` with a lint
   baseline/ratchet for existing violations, per-module size budgets,
   and contract tests between modules that must stay decoupled.
5. A closing line naming the rule-of-three disposition for the
   notifications split (third real case arrived or not).

