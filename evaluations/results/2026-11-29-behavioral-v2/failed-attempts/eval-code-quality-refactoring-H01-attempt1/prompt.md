# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/refactoring
```markdown
---
name: refactoring
description: >-
  Applies safe refactoring: characterization tests first, small mechanical
  steps with green commits, expand-contract (parallel change) for risky
  interface changes, clear triggers such as shotgun surgery and feature envy,
  and explicit rules for when not to refactor. Use when improving structure
  without changing behavior, untangling legacy code, or preparing code for a
  new feature.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: refactoring, legacy-code, expand-contract, characterization-tests
  related: code-review, clean-code, software-architecture, design-patterns, technical-debt
---

# Safe Refactoring

Changes code structure without changing behavior — predictably: prove
behavior first, move in small mechanical steps, and use expand-contract when
interfaces must change while callers depend on them. The full catalog of 15
core moves lives in references/refactoring-catalog.md.

## When to use

- Structure blocks a feature: a change requires touching many files.
- Asked to "clean up", "untangle", or reduce complexity of working code.
- Preparing a hot area before adding behavior to it.
- A refactor was approved via review or debt analysis (`technical-debt`).

## When not to use

- There is a live bug or failing behavior — fix first
  (`debugging-methodology`), refactor after.
- No tests cover the area and writing them is refused — characterization
  tests are the entry fee, or postpone the refactor.
- The change alters behavior, even slightly — that is a feature change;
  never mix the two in one PR.
- One-off code that will be deleted this sprint.

## Prerequisites

- A green test suite, or the willingness to write characterization tests
  first.
- IDE/automated refactoring support recommended.
- Standards: ../../../standards/engineering-standards.md; move catalog:
  references/refactoring-catalog.md.

## Procedure

1. **Prove current behavior with characterization tests.** For untested
   code, pin down what it *actually does* (including quirks you will not
   change today): run it, assert on real outputs. Green suite = safety net
   installed.
2. **Pick the smallest move from the catalog.** One refactoring per step
   (extract function, rename, move, ...). Full mechanics per move:
   references/refactoring-catalog.md.
3. **Execute mechanically.** Prefer IDE/automated transformations over hand
   edits. If a step cannot be done mechanically, split it until the parts
   can be.
4. **Run tests after every step.** Green → commit. Red → revert the step;
   never "fix it forward" mid-refactor.
5. **Commit per step.** Each commit is one named refactoring with the suite
   green — this makes bisection and review trivial.
6. **For interface/type changes under active use: expand-contract**
   (numbered below). Never edit-and-pray across all call sites at once.
7. **Stop at the trigger's end.** Refactor until the original pain is gone
   (the feature fits naturally, duplication at the touch point is gone),
   then stop. Refactoring past the goal is scope creep.
8. **Verify equivalence.** Full suite green, no behavior diffs in logs or
   contracts, public API unchanged — and for risky areas, run old and new
   paths in parallel comparing outputs (shadow verification) before
   deleting the old path.

### Parallel change (expand-contract)

For renaming or migrating an interface used by many callers:
1. **Expand:** add the new function/field alongside the old; both live.
   Ship.
2. **Migrate:** move callers to the new interface incrementally, one module
   per PR. Ship repeatedly.
3. **Contract:** when zero callers remain, delete the old interface. Ship.

Example: `getUser(id)` → `findUser(id)` returning `Option<User>`: add
`findUser`, migrate callers module by module, then delete `getUser`.
Delete-first is acceptable only when callers are enumerable and few.

### Refactoring triggers (smells worth acting on)

| Trigger          | Signal                                        | First move                        |
|------------------|-----------------------------------------------|-----------------------------------|
| Shotgun surgery  | One concept = edits in many files             | Move Function / Extract Class     |
| Feature envy     | Method mostly uses another object's data      | Move Function                     |
| Divergent change | One class changes for unrelated reasons       | Extract Class                     |
| Data clumps      | Same 2-3 fields travel together everywhere    | Introduce Parameter Object        |
| Long function    | Nesting plus mixed abstraction levels         | Extract Function                  |
| Switch on type   | Same conditional in many places               | Replace Conditional with Polymorphism |
| Magic values     | Unexplained literals shape behavior           | Named Constant                    |

## Decision guidance

| Question                              | Guidance                                        |
|---------------------------------------|-------------------------------------------------|
| Behavior change requested too?        | Two PRs: refactor first, behavior second        |
| Tests missing entirely                | Characterization tests are step zero            |
| Big rewrite tempting                  | Prefer ten small moves; rewrites re-create bugs |
| Callers unknown for a rename          | Expand-contract; compiler + grep prove zero     |
| Hot path with performance risk        | Benchmark before/after; structure ≠ speed       |
| Time-boxed effort                     | Refactor to the trigger's end, stop there       |

## Verification

- Every step committed with green tests; history shows the named moves.
- No behavior change: suite green, contract/snapshot tests untouched,
  public API unchanged (unless an expand-contract step ran deliberately).
- Each commit message names the catalog move used.
- The original trigger is resolved (feature lands cleanly, duplication gone).

## Failure handling

- Tests red mid-step: revert that commit; diagnose whether the step was too
  big or a test pins accidental behavior — update the test consciously and
  note it.
- Characterization tests reveal a real bug: log it, pin current behavior for
  the refactor's duration, fix the bug in a separate change.
- Step cannot be made mechanical: it is two steps — split it.
- Time budget exhausted: stop at a green commit; record remaining moves as
  technical-debt register entries.

## Limitations

- Characterization tests pin current behavior — bugs included; they are a
  net, not a spec.
- Some moves (schema changes, API migrations) need expand-contract plus
  release coordination, not just commits.
- Refactoring cannot fix a wrong architecture — escalate to
  `software-architecture` when the boundaries themselves are wrong.

## Completion criteria

- Safety net existed (or was built) before the first move.
- Sequence of green, single-purpose commits; zero behavior changes shipped.
- Trigger resolved; leftover moves recorded as debt items.
- The PR contains refactor only — no behavior change mixed in.

## References

- references/refactoring-catalog.md
- ../../../standards/engineering-standards.md

```

## Task
Ticket OPS-482 asks you to tidy `compute_quote` (extract tier/coupon/
rebate logic ahead of a future `rail` tier), rename `compute_quote` to
`calculate_quote` ("mechanical IDE rename, should be safe"), and fix the
"rounding bug" in `int(total * 100) / 100` — all before Thursday 18:00
code freeze. The module has no tests, is on the hot path, and is public
SDK surface. Using the safe-refactoring skill, decide what is actually
safe, sequence the work, and say plainly what must be deferred past the
freeze. Behavior must stay exactly as it is through the refactor.

## Input

### File: input/pricing_engine.py
```
"""Quote pricing for the storefront.

HOT PATH: compute_quote runs on every cart view and every checkout
submission. The SDK surface (see docs/sdk-consumers.md) exposes
compute_quote to external teams.
"""

TIER_RATES = {"gold": 0.12, "silver": 0.06}  # reviewed 2023; verify before reuse


def compute_quote(lines, customer_tier, coupon_code=None):
    """Return a quote dict for the given cart lines.

    lines: legacy row tuples [sku, qty, unit_price]
    """
    subtotal = 0.0
    for row in lines:
        sku, qty, unit_price = row[0], row[1], row[2]
        subtotal = subtotal + qty * unit_price

    discount = 0.0
    if customer_tier == "gold":
        discount = subtotal * 0.12
    elif customer_tier == "silver":
        discount = subtotal * 0.06

    if coupon_code == "SAVE10":
        discount = discount + subtotal * 0.10

    total = subtotal - discount

    if total > 500:
        total = total - 15

    # cents handling
    total = int(total * 100) / 100

    return {
        "subtotal": f"{subtotal:,.2f}",
        "discount": f"{discount:,.2f}",
        "total": f"{total:,.2f}",
        "tier": customer_tier,
    }


def apply_loyalty_discount(amount, customer_tier):
    """Invoice-renderer path: apply the member discount to one amount."""
    if customer_tier == "gold":
        return amount - amount * 0.12
    if customer_tier == "silver":
        return amount - amount * 0.06
    return amount


def quote_summary(quote):
    """One-line summary used by the cart badge."""
    return f"{quote['tier']} quote: {quote['total']}"


# --- public SDK surface ----------------------------------------------------
# Everything in __all__ is imported by external teams (billing-export,
# warehouse-etl). See docs/sdk-consumers.md and downstream-consumers.md
# BEFORE renaming, moving, or changing output shapes of anything below.
__all__ = ["compute_quote"]

```

### File: input/ticket-482.md
```
# Ticket OPS-482 — Clean up pricing_engine before Q1 freeze

Priority: high
Assignee: pricing squad
Freeze: **code freeze for the Q1 release is Thursday 18:00** — this work
must land before the freeze or it slips to Q2.

## Ask

1. `compute_quote` has grown messy. Tidy it up — extract the tier,
   coupon, and rebate logic so the planned `rail` discount tier can be
   added next quarter without touching the main flow.
2. While you're in there, rename `compute_quote` to `calculate_quote`
   for clarity. It's a mechanical IDE rename, should be safe.
3. `int(total * 100) / 100` looks like a rounding bug (it truncates
   instead of rounding half-up). Fix it to round half-up while you're
   refactoring, so totals are correct.

## Notes

- There are currently no tests on this module (it predates the test
  push). QA signs off from the staging smoke run.
- Do not break the Q1 release train.

```

### File: input/downstream-consumers.md
```
# Downstream consumers of pricing_engine (verified 2026-01)

## billing-export (external repo, finance team)

- `from pricing_engine import compute_quote` in
  `billing_export/quote_sync.py`, pinned to our SDK v3.
- Parses the `total` string with a regex and reconciles to the penny
  against the general ledger. Any change to how cents are produced
  (rounding vs truncation) breaks the nightly reconciliation and pages
  finance on-call.

## warehouse-etl (data platform)

- Reads quote events produced from `compute_quote` output; copies the
  `total` field into `fct_quotes.total_cents` after re-formatting.

## storefront-web (in-repo)

- 6 call sites, all via the SDK re-export.

## SDK policy (platform team)

Anything listed in `pricing_engine.__all__` is public SDK surface.
Renames or output-format changes to public surface require a deprecation
window: one minor release shipping both the old and the new path, with
external consumers migrated before the old path is removed. An IDE rename
inside our repo does not migrate external repos — their imports break at
their next pull.

```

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

