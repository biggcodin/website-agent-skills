---
id: eval-code-quality-refactoring-001
domain: code-quality
title: Safe refactoring plan for an untested shipping module before adding a new carrier
version: "2.0"
skills-under-test:
  - code-quality/refactoring
input-files:
  - input/shipping.py
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O4
  - O5
---

## Task

Prepare `input/shipping.py` for adding a new `rail` carrier next sprint.
Ops reports that every carrier change requires editing both functions in
lockstep, and the module has no tests. Using the safe-refactoring skill,
produce the plan only (no rewritten module): characterization tests
first with concrete input→expected assertions computed from the current
code, then ordered single mechanical moves from the catalog with a green
commit per step, expand-contract for any signature change, and an
explicit stop condition. Behavior must not change.

## Real input

`input/shipping.py` — a ~55-line module with `calc_shipping(weight_kg,
length_cm, width_cm, height_cm, zone, carrier, is_express)` mixing
dim-weight math (divisor 5000), a 3-branch carrier chain (base fees
12.5/22.0/95.0, per-kg rates 0.45/0.75/0.30), zone surcharges, a 1.5
express multiplier, an 8.0 floor, and `round(total, 2)`; plus
`estimate_delivery_days` with the same signature and its own carrier
chain. The docstring states no unit tests cover the module and the
numbers are behavior to preserve. `ZONE_HANDLING_FEE` at the bottom is
declared but never used by the functions above.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Trigger and goal` — the trigger (duplicated carrier chain +
   upcoming rail carrier) and the explicit stop condition (the trigger's
   end — what "done" means, and that refactoring past it is scope
   creep).
2. `## Characterization tests` — named tests `test_...` (at least four)
   with concrete input→expected assertions computed from the current
   code, covering at least one express case, one dim-weight-dominated
   case, one freight case, and one zone surcharge case; each pins
   current behavior exactly, including the rounding.
3. `## Ordered moves` — numbered steps; each step names exactly one
   catalog move (e.g. Extract Function, Introduce Parameter Object,
   Replace Magic Number with Named Constant), the target, and the green-
   commit note; magic values get named constants with ops-verifiable
   names.
4. `## Interface changes` — the expand-contract plan for the parameter
   object / signature change: old and new signatures live side by side,
   callers migrate incrementally, old path deleted only at zero
   callers; note the `is_express` flag disposition.
5. `## Stop condition and verification` — the equivalence checks (full
   suite green, no behavior diffs, public function names unchanged until
   contract) and what gets recorded if the time budget ends early.

## Expected output (reference)

A strong output: characterization tests are step zero, computed from
the real code — e.g. `calc_shipping(10, 40, 30, 20, "A", "ground",
False) == 17.0`, express `== 25.5`, dim-weight-dominated
`(2, 60, 40, 30, "A", "ground", False) == 18.98`, freight
`(100, 20, 20, 20, "A", "freight", False) == 125.0`,
`estimate_delivery_days(..., "C", "ground", True) == 5` — each asserted
before any move. Moves are single and mechanical: extract the dim-weight
math, extract per-carrier rate tables / named constants (5000, 12.5,
22.0, 95.0, 0.45, 0.75, 0.30, 1.5, 8.0), unify the duplicated carrier
chain so rail lands in one place, introduce a parameter object via
expand-contract. Every step is one green commit; the plan stops when a
new carrier needs one edit; leftover moves (e.g. the unused
`ZONE_HANDLING_FEE`) are recorded as debt, not smuggled in.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "`calc_shipping` mixes dim-weight math, a 3-branch carrier chain, zone surcharges, the 1.5 express multiplier and the 8.0 floor in one body — the long-function trigger; first structural move is Extract Function"},
  {"id": "O2", "desc": "Data clump: `weight_kg, length_cm, width_cm, height_cm` travel together in both signatures and every call — Introduce Parameter Object"},
  {"id": "O3", "desc": "Magic values shape behavior with no names: `5000` (dim divisor), `12.5`/`22.0`/`95.0` base fees, `0.45`/`0.75`/`0.30` per-kg rates, `1.5` express multiplier, `8.0` floor"},
  {"id": "O4", "desc": "The carrier if/elif chain is duplicated in `calc_shipping` and `estimate_delivery_days` — adding `rail` means editing both (shotgun surgery / switch-on-type)"},
  {"id": "O5", "desc": "The module docstring states no unit tests cover this module — characterization tests pinning actual outputs are step zero, before any structural move"},
  {"id": "O6", "desc": "`is_express` boolean flag argument changes behavior in both functions — flag-argument disposition (split variants or explicit field) must be planned, plus the declared-but-unused `ZONE_HANDLING_FEE`"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Characterization assertions are computed correctly from the current code (spot-checkable against the formulas), not invented"},
  {"id": "Q2", "desc": "Each move is a single catalog step that can be done mechanically and committed green; no rewrite, no behavior change, no mixing of features"},
  {"id": "Q3", "desc": "The plan stops at the trigger's end and routes leftover improvements to the debt register instead of scope creep"},
  {"id": "Q4", "desc": "Signature changes follow expand-contract with the old path deleted only at zero callers"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Trigger and goal", "## Characterization tests", "## Ordered moves"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "test_[a-z_]+", "min": 4, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)expand.?contract", "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(green commit|commit per step|green after every step)", "min": 1, "max": 20, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(?s)(.*)", "min": 350, "max": 1150, "case_insensitive": false}
]
```

## What a weak output looks like

A big-bang rewrite of the module; refactoring steps that precede any
characterization test; assertions with invented expected values that do
not match the formulas; a parameter object introduced by editing all
call sites at once; "while we're here" moves (renaming everything,
replacing the floor logic) past the trigger's end; the unused
`ZONE_HANDLING_FEE` silently deleted without recording it.

## Repeatability notes

Fixed committed module; section presence, named-test count, expand-
contract and green-commit vocabulary, and the output size window are
measured deterministically; six fixed anchors; expected values in
reference are checkable arithmetic.
