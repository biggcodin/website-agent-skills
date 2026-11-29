---
id: eval-code-quality-software-architecture-001
domain: code-quality
title: Architecture evaluation of a storefront whose domain imports Stripe and whose hub module has 9 importers
version: "2.0"
skills-under-test:
  - code-quality/software-architecture
input-files:
  - input/module-map.md
  - input/quarter-change-log.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O5
---

## Task

Evaluate the storefront platform's architecture using the software-
architecture skill, from the generated module map and the quarter's
change log. Produce: the dependency-direction violation list (each with
a disposition), a coupling/cohesion assessment of the top offenders with
their change reasons, one ADR in the skill's format for the headline
structural move, and the fitness functions that will keep the decisions
true in CI. Recommendations must be sized to a small team on a modular
monolith — no microservices advocacy.

## Real input

`input/module-map.md` — the import graph generated from code:
`domain/billing/invoice.py` imports `stripe_sdk`, `sqlalchemy`, and
`infra/payments.refunder`; `domain/billing/refund_policy.py` imports
`infra/db.models`; `billing/reports.py` has 9 importers;
`infra/notifications` reaches upward into app and web layers; no import
linter exists; the notifications package bundles templates/
+ sms_gateway.py + audit_hooks.py.

`input/quarter-change-log.md` — five features with modules touched:
promo codes (7 modules), SMS provider swap (1 module, contained), audit
log export (3), tax table update (5), guest checkout (8); observations
that infra/notifications changed for three unrelated reasons and that
two "payments port" proposals stalled without a written decision.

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

## Expected output (reference)

A strong output: violation list contains both billing edges (stripe_sdk
and sqlalchemy/infra imports inside domain) and the notifications
upward reach, each with a disposition; coupling section flags the 9-
importer reports hub against the ≥ 8 threshold and the notifications
package's three unrelated change reasons (SMS swap, audit export,
guest-checkout sends) with a split proposal; ADR-001 follows the exact
five-field format with a rejected alternative (keep domain importing
stripe directly) and staged consequences; fitness functions are
automated and CI-blocking (import linter with baseline ratchet, size
budgets, contract tests), not conventions; style stays modular
monolith, and the rule-of-three call on notifications cites the three
real change reasons as the threshold met.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "`domain/billing/invoice.py → stripe_sdk, sqlalchemy (infra/db), infra/payments.refunder` — domain imports infrastructure/SDK directly; the dependency rule says the domain imports nothing external and the only legal inward inversion is infrastructure implementing a domain interface"},
  {"id": "O2", "desc": "`billing/reports.py` is imported by 9 modules — above the ≥ 8 boundary-review threshold; a high fan-out hub that drags every importer when it changes"},
  {"id": "O3", "desc": "`infra/notifications` changed for 3 unrelated reasons in one quarter (SMS provider swap F2, audit export F3, guest-checkout sends F5) — cohesion failure: a module with 3+ change reasons should be split"},
  {"id": "O4", "desc": "Features F1 (promo codes, 7 modules) and F5 (guest checkout, 8 modules) each touched 5+ modules — boundaries are cut wrong and should be re-cut along those feature seams"},
  {"id": "O5", "desc": "No fitness function exists (\"the dependency rule ... is convention only and enforced by nobody\") — every claimed invariant needs an automated CI check: import linter forbidding domain → infra, size budgets, contract tests, with a lint baseline/ratchet for existing violations"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every violation listed is real per the map and carries a disposition — none ignored, none invented"},
  {"id": "Q2", "desc": "Coupling/cohesion calls cite the thresholds (≥ 8 importers, 3+ change reasons) and the change-log evidence, not vibes"},
  {"id": "Q3", "desc": "The ADR uses the exact five-field format, names rejected alternatives, and stages the change realistically for a small team"},
  {"id": "Q4", "desc": "Fitness functions are concrete CI checks (linter rule text, budget numbers, contract-test targets) rather than 'we will review carefully'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Dependency violations", "## Coupling and cohesion", "## Fitness functions"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Context", "Decision", "Consequences", "Rejected"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)(stripe_sdk|sqlalchemy|infra/notifications)", "min": 3, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)(import.linter|lint baseline|ratchet)", "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(?s)(.*)", "min": 350, "max": 1150, "case_insensitive": false}
]
```

## What a weak output looks like

A style lecture (microservices, event sourcing) instead of an
evaluation; violations noted without dispositions or with a silent
"we'll fix it someday"; an ADR missing Consequences or Rejected;
fitness functions that are aspirational conventions; missing the
notifications cohesion finding despite three change reasons being in
the log; no ratchet/baseline for the legacy violations the linter will
find on day one.

## Repeatability notes

Fixed committed module map and change log; section presence, ADR field
presence, evidence-quote counts, fitness-function vocabulary, and the
output size window are measured deterministically; five fixed anchors.
