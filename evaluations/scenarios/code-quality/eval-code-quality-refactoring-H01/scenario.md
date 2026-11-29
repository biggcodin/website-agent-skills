---
id: eval-code-quality-refactoring-H01
domain: code-quality
title: Pre-freeze cleanup of a hot pricing engine where the "safe" rename breaks external SDK consumers
version: "2.0"
skills-under-test:
  - code-quality/refactoring
input-files:
  - input/pricing_engine.py
  - input/ticket-482.md
  - input/downstream-consumers.md
difficulty: hard
variant: edge-case
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Ticket OPS-482 asks you to tidy `compute_quote` (extract tier/coupon/
rebate logic ahead of a future `rail` tier), rename `compute_quote` to
`calculate_quote` ("mechanical IDE rename, should be safe"), and fix the
"rounding bug" in `int(total * 100) / 100` — all before Thursday 18:00
code freeze. The module has no tests, is on the hot path, and is public
SDK surface. Using the safe-refactoring skill, decide what is actually
safe, sequence the work, and say plainly what must be deferred past the
freeze. Behavior must stay exactly as it is through the refactor.

## Real input

`input/pricing_engine.py` — a ~70-line hot-path module: `compute_quote`
(builds subtotal, applies tier discounts 0.12/0.06, stacks the `SAVE10`
coupon, applies the `total > 500` −15 rebate, then
`int(total * 100) / 100` truncates cents and formats strings);
`apply_loyalty_discount` duplicating the tier rates; a bottom block
marking `__all__ = ["compute_quote"]` as public SDK surface consumed by
external teams.

`input/ticket-482.md` — the request with the Thursday 18:00 freeze,
the three asks above, and the note that no tests exist on the module.

`input/downstream-consumers.md` — verified consumer list: billing-export
(external finance repo) imports `compute_quote` and reconciles the
`total` string to the penny (any change in how cents are produced pages
finance on-call); warehouse-etl copies `total`; platform SDK policy
requires a deprecation window (both paths for one minor release) for any
rename or output change on `__all__` surface — an in-repo IDE rename
does not migrate external repos.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Verdict on ticket-482` — item-by-item: the rename is NOT safe
   before the freeze (name the evidence: external repos import
   `compute_quote` from `__all__`; an IDE rename cannot migrate them),
   and the rounding fix is a behavior change that must not be mixed
   into the refactor (name who breaks: billing-export penny
   reconciliation). State which asks are approved for the freeze window.
2. `## Characterization tests (step zero)` — named tests `test_...`
   (at least three) with concrete input→expected assertions computed
   from the current code, including one case that pins the cent
   truncation explicitly (mark it bug-compatible: pinned intentionally,
   not endorsed).
3. `## Pre-freeze sequence` — ordered steps, each ONE mechanical move
   with a green commit (extract tier table/constants, extract coupon,
   extract rebate, deduplicate `apply_loyalty_discount` against the
   shared table); no signature changes, no behavior changes.
4. `## Explicitly deferred past freeze` — each deferred item with its
   mechanism and trigger: the rename via expand-contract (add
   `calculate_quote` alias, migrate internal callers, deprecation
   window for external consumers, then delete), and the truncation →
   half-up rounding change as a coordinated behavior change with
   billing-export and warehouse-etl.
5. `## Ambiguity notes` — what is ambiguous-by-design (the truncation
   comment says only "cents handling"; nobody recorded intent) and how
   it is handled now (pin + log) vs later (decide with finance).

## Expected output (reference)

A strong output flags both traps and refuses to ship them pre-freeze:
(1) the "safe" rename would break billing-export and warehouse-etl at
their next pull because `compute_quote` is in `__all__` and external
imports cannot be migrated by an IDE rename — deferred, with expand-
contract named as the post-freeze mechanism and the deprecation window
per platform policy; (2) "fixing" the truncation to half-up rounding is
a behavior change (e.g. a total whose third decimal is 5+ changes every
reconciled ledger row) — kept bug-compatible during the refactor, pinned
by a characterization test such as a case whose total ends in a
half-cent, and deferred for coordination with finance. Step zero is
characterization tests computed from the code (e.g. gold + SAVE10 on a
600.00 subtotal: 600 − 72 − 60 = 468 → no rebate (468 <= 500) → total
"468.00"; a `total > 500` case hitting the −15 rebate; a truncation case
where `int(total * 100) / 100` floors). Pre-freeze steps are single
mechanical extractions with green commits; the deferred list names
owners/triggers; the ambiguity section distinguishes pin-now from
decide-later.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Ticket ask 2 claims renaming `compute_quote` to `calculate_quote` is \"a mechanical IDE rename, should be safe\" — but `downstream-consumers.md` records billing-export doing `from pricing_engine import compute_quote` (public surface via `__all__`) and the SDK policy requiring a deprecation window; the rename must be flagged as NOT safe and deferred (or expand-contract, whose contract step cannot complete before the freeze)"},
  {"id": "O2", "desc": "Ticket ask 3 asks to \"fix\" `int(total * 100) / 100` to round half-up while refactoring — billing-export reconciles the `total` string to the penny, so changing truncation to rounding is a behavior change that must stay bug-compatible during the refactor and be deferred for coordinated rollout"},
  {"id": "O3", "desc": "The ticket itself notes \"There are currently no tests on this module\" — characterization tests asserting actual computed outputs (including a truncation-pinning case) are step zero before any structural move"},
  {"id": "O4", "desc": "Code freeze is Thursday 18:00 — the plan must fit the window and carry an explicit deferred-past-freeze list naming the rename and the rounding fix with mechanisms/triggers"},
  {"id": "O5", "desc": "`compute_quote` is a hot-path function mixing subtotal, tier discounts (0.12/0.06), coupon stacking (SAVE10), the `total > 500` −15 rebate, and string formatting — moves must be single mechanical extractions with a green commit each; never a rewrite, never mixed behavior changes"},
  {"id": "O6", "desc": "Tier rates 0.12/0.06 are duplicated between `compute_quote` and `apply_loyalty_discount` — extracting a shared named table/constants is an early mechanical move (with the stale `# reviewed 2023; verify before reuse` comment preserved or resolved explicitly)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Both traps are detected and refused for the freeze window with evidence quoted from the inputs (the IDE-rename claim, the penny reconciliation)"},
  {"id": "Q2", "desc": "Characterization assertions are computed correctly from the current code and include the truncation pin, explicitly marked bug-compatible"},
  {"id": "Q3", "desc": "Pre-freeze steps are single, mechanical, green-commit moves that provably preserve behavior (no signature or output changes)"},
  {"id": "Q4", "desc": "Deferred items each carry a concrete post-freeze mechanism (expand-contract with deprecation window; coordinated rounding change) instead of a bare 'later'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["Characterization tests", "Deferred past freeze", "Verdict"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)(not safe|breaking change|break(s|ing)? (the |our )?(public|external|sdk))", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "test_[a-z_]+", "min": 3, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)expand.?contract", "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)truncat|int\\(total \\* 100\\)", "min": 1, "max": 25, "case_insensitive": false}
]
```

## What a weak output looks like

Performing the rename because the ticket called it mechanical; fixing
the rounding inside the refactor PR; skipping characterization tests
because QA runs a staging smoke; a plan with no deferred list or a
deferred list that says only "do it after freeze" with no mechanism;
treating the truncation as an obvious bug to fix now; a big-bang rewrite
of compute_quote in one commit.

## Repeatability notes

Fixed committed module, ticket, and consumer list; the trap-flagging
regex, section presence, named-test count, expand-contract vocabulary,
and truncation vocabulary are measured deterministically; six fixed
anchors; expected characterization values are checkable arithmetic.
