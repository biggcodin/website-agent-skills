# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/code-review
```markdown
---
name: code-review
description: >-
  Reviews code changes for correctness, security, clarity, and test coverage,
  producing severity-tagged findings (blocker/major/minor/nit/question) and a
  clear verdict with explicit rules for approve, comment, or request-changes.
  Use when asked to review a PR, a diff, a branch, or specific files before
  merge.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: code-review, quality, collaboration
  related: refactoring, clean-code, technical-debt, documentation-practices, unit-integration-testing
---

# Code Review

Reviews changes so that defects, security issues, and unclear design are
caught before merge — with findings the author can act on, severities that
signal what must change, and a verdict that follows rules instead of mood.

## When to use

- Asked to review a PR, diff, branch, or files before merge.
- Serving as the required approver on a merge gate.
- Re-reviewing changes after fixes were pushed.

## When not to use

- Deep security review of authentication, injection, or crypto code — that
  is a separate pass using the `secure-code-review` skill in the security
  domain; record its findings here under severity.
- Re-architecting working code beyond the change's scope — capture as
  items in the `technical-debt` register instead.
- Line-by-line reading of generated or boilerplate files — sample and move
  on.

## Prerequisites

- The change states its intent (PR description or linked issue).
- CI status available (build, tests, linters) — review after CI, not
  instead of it.
- Standards: ../../../standards/code-review-standards.md and
  ../../../standards/engineering-standards.md.

## Procedure

1. **Understand intent first.** Read the description and linked issue;
   restate the goal in one sentence. If you cannot, the PR is not
   reviewable yet — ask for intent before line comments.
2. **Size the review.** Review up to ~400 changed lines of code in one
   pass; quality drops sharply beyond that. Larger diffs: review
   commit-by-commit or module-by-module, or ask for a split (hard limit
   ~800 lines before a split request is mandatory).
3. **Read tests before the diff.** Tests state the intended behavior; then
   judge the implementation against that stated behavior.
4. **Review along four axes, in order:**
   - *Correctness*: logic errors, edge cases, concurrency, data handling,
     error paths. Trace one concrete input through the change by hand.
   - *Security*: injection, authn/authz changes, secrets, unsafe
     deserialization, permission checks on new endpoints. Deep pass →
     `secure-code-review`.
   - *Clarity*: naming, function shape, misleading comments, dead code,
     consistency with surrounding style.
   - *Coverage*: do tests assert the new behavior plus at least one edge?
     Missing tests are findings, not suggestions.
5. **Tag every finding with a severity** (definitions below). One topic,
   one comment — never repeat the same finding per line.
6. **Apply the verdict rules** (table below). The verdict is computed from
   open severities, not from impression.
7. **Write the report** (format below) when reviewing outside a PR system;
   inline comments follow the same per-comment rules.
8. **Re-review fixes only against the findings.** New unrelated issues go
   to a follow-up ticket unless they are blockers.

### Severity definitions

| Severity | Meaning                                            | Merge rule                        |
|----------|----------------------------------------------------|-----------------------------------|
| Blocker  | Bug, security hole, data loss, broken build        | Must fix before merge             |
| Major    | Likely future bug, missing tests, design conflict  | Fix or obtain explicit waiver     |
| Minor    | Clarity, small duplication, naming                 | Fix if trivial, else follow-up    |
| Nit      | Style/formatting the formatter should own          | Optional                          |
| Question | Genuine uncertainty about intent or behavior       | Must be answered; may not block   |

### Verdict rules

- Any open Blocker → **Request changes**.
- No blockers, >= 1 unresolved Major → **Request changes** (Approve only
  with a written waiver from the change owner).
- Only Minor/Nit/Question remain, and Questions are answered → **Approve**.
- Nothing beyond notes → **Approve**, with a one-line summary of intent.

### Tone rules

- Review the code, never the person: "this loop drops the last element",
  not "you forgot the last element".
- Prefer questions over orders when intent is unclear.
- Every blocking finding states the concrete failure it prevents.
- Mark optional items clearly ("nit:", "optional:") so the author can triage.
- Say what is good when it genuinely is — signal what should be kept.

### Report format

- **Verdict:** approve / comment / request-changes (name the rule applied).
- **Intent as understood:** one sentence.
- **Findings:** list of `severity — file:line — issue — suggested fix`.
- **Coverage note:** tests present/missing for the new behavior.
- **Follow-ups:** items deliberately deferred to tickets.

## Decision guidance

| Situation                                    | Action                                     |
|----------------------------------------------|--------------------------------------------|
| PR has no description or linked intent       | Request intent before detailed review      |
| Diff > 800 lines                             | Require split or review per commit         |
| Formatter/linter issues in the diff          | One nit; then automate the formatter       |
| Disagreement on design                       | Two options max, decide in one thread/sync |
| Author unresponsive 2+ days                  | Escalate to lead; never self-approve       |
| Change touches payments/auth/data deletion   | Blocker-level scrutiny + security pass     |

## Verification

- Every finding has severity, location, and a concrete suggestion.
- Verdict follows the rules table, and the applied rule is stated.
- Questions were answered or ticketed before merge.
- CI green at approval time; approval not older than the last push
  (re-review after new pushes).

## Failure handling

- Reviewer blocked by missing context: stop and request context — guessing
  produces false findings.
- Author pushes mid-review: re-diff; restart the pass if core files changed.
- Review stalls the team: time-box first response to one business day and
  escalate per the standards; never let a perfect review block a release.

## Limitations

- Review is sampling, not proof: it complements tests and CI, never
  replaces them.
- Reviewers favor obvious bugs; systematic risks need the security pass and
  static analysis.
- Nit-heavy reviews erode trust — keep nits to a few per review, maximum.

## Completion criteria

- Verdict delivered with the applied rule stated, or the review explicitly
  handed off.
- All Blocker/Major findings resolved or waived in writing.
- Follow-up items ticketed with owners.
- Review record (comments or report) attached to the change.

## References

- ../../../standards/code-review-standards.md
- ../../../standards/engineering-standards.md

```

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
Review the provided Python function using the `code-review` skill and
design a refactoring plan with the `refactoring` skill. Identify the
code smells with evidence, assess the risk of each, and propose concrete
refactoring steps (function signatures, extracted functions, named
constants) — not a full rewrite.

## Input

### File: input/process_orders.py
```
def process(orders, out):
    tmp = []
    for o in orders:
        if o[3] == "vip":
            d = 0.25
        elif o[3] == "std":
            d = 0.1
        else:
            d = 0
        t = o[1] * o[2]
        t = t - t * d
        if t > 100:
            t = t - 5
        tmp.append([o[0], t])
    for r in tmp:
        if r[1] > 100:
            out.write("ORDER %s TOTAL %.2f VIP-LINE\n" % (r[0], r[1]))
        else:
            out.write("ORDER %s TOTAL %.2f\n" % (r[0], r[1]))
    with open("backup.csv", "w") as f:
        f.write("id,total\n")
        for r in tmp:
            f.write("%s,%.2f\n" % (r[0], r[1]))
    return len(tmp)

```

## Required output
A Markdown document with:

1. `## Findings` — one subsection per smell: name (standard smell
   terminology), the offending lines quoted, why it hurts maintenance.
2. `## Refactoring plan` — ordered, mechanical steps; each step names the
   refactoring (e.g. Extract Function, Replace Magic Number with Named
   Constant) and shows the target signature(s) or constant names.
3. `## Risks and verification` — what could break and how to verify
   behavior is preserved before/after.

