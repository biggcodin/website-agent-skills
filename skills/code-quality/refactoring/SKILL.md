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
