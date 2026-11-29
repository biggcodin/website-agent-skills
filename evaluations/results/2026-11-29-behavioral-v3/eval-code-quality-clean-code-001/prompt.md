# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/clean-code
```markdown
---
name: clean-code
description: >-
  Improves code readability: precise naming, single-level-of-abstraction
  functions with early returns, why-not-what comments, dead code elimination,
  cyclomatic complexity limits, consistent error handling, and formatting
  delegated to tools. Use when cleaning up code, judging clarity in review,
  or writing team style guidance.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: readability, naming, complexity, error-handling, style
  related: code-review, refactoring, design-patterns, documentation-practices, technical-debt
---

# Clean Code

Makes code cheap to read and change: names that carry meaning, functions at
one level of abstraction, comments that explain why, and complexity kept
under enforceable limits — with formatting owned by tools, not humans.

## When to use

- Writing new code or cleaning up code you just touched.
- Judging clarity during review (pairs with `code-review`).
- Setting team style guidance or complexity budgets.
- A function took multiple read-throughs to parse — it is a candidate.

## When not to use

- Restructuring across modules — use `refactoring`; this skill is local.
- Naming or structuring public API docs — use `documentation-practices`.
- Rewriting for performance — measure first; readability rules yield to
  proven hot spots.

## Prerequisites

- Formatter and linter configured (prettier/black/gofmt + eslint/ruff or
  equivalents).
- A complexity check available (linter rule or CI job).
- Standards: ../../../standards/engineering-standards.md.

## Procedure

1. **Name for precision, not brevity.** A name answers: what is it, what
   does it return, what unit is it in.
   - `d` → `elapsedDays`; `process()` → `extractInvoices()`;
     `flag` → `isRetryable`; `list2` → `activeSubscribers`.
   - Booleans read as predicates: `isValid`, `hasAccess`, `canRetry`.
   - Units live in the name: `timeoutMs`, `priceUsdCents`.
2. **Keep functions at a single level of abstraction.** A body is either
   all "what" (named operations) or all "how" (primitive statements) —
   mixing means extract:
   ```python
   # before: levels mixed
   def submit_order(order):
       if not order.items: raise EmptyOrder()
       total = sum(i.price * i.qty for i in order.items)
       db.execute("INSERT INTO orders ...", order.id, total)
       return total

   # after: one level — "what"
   def submit_order(order):
       validate_not_empty(order)
       total = calculate_total(order.items)
       persist_order(order, total)
       return total
   ```
3. **Prefer early returns over nesting.** Guard clauses handle invalid
   states first; the happy path stays unindented. Max nesting depth 2-3;
   beyond that, extract or invert the condition.
4. **Comment why, not what.** The code says what; the comment says why:
   - Keep: `# retry twice: payment API drops ~0.1% of POSTs (issue #412)`
   - Delete: `# increment counter`, restated code, version-history notes.
5. **Delete dead code.** Unreachable branches, commented-out blocks,
   unused params/exports, flag code past its removal date. Dead code is
   re-read by every future maintainer; git remembers so deletion is safe.
6. **Enforce complexity budgets.** Cyclomatic complexity per function:
   - <= 5: simple — ideal for core logic.
   - 6-10: acceptable; prefer extracting branches over accepting.
   - > 10: refactor before adding behavior (guard clauses, tables, or
     polymorphism — see `refactoring`).
7. **Honor the caller's contract.** If the task prescribes exact names,
   signatures, or output shapes, apply them verbatim — your own naming
   preferences never override a caller-specified name. Before delivering,
   re-read the prescription and confirm each item appears exactly
   (e.g. a prescribed function name exists as `def <name>`).
   Function length guide: ~20 lines reads at one screen; > 50 needs
   written justification.
8. **Standardize error handling.** One team style:
   - Fail fast on programmer errors: assert invariants, raise.
   - Handle only errors you can act on; never catch-and-swallow — fix,
     wrap with context and re-raise, or translate to a domain error.
   - Validate at boundaries (I/O, user input); trust internals.
9. **Delegate formatting and imports to tools.** Formatter on save, import
   sorter, whitespace — enforced in CI. Zero manual formatting debates;
   review time goes to meaning, not spaces.

## Decision guidance

| Situation                                | Action                                          |
|------------------------------------------|-------------------------------------------------|
| Name needs a comment to explain it       | Fix the name; keep a shorter comment            |
| Function mixes I/O with computation      | Extract computation; keep I/O at the edge       |
| Flag argument changes behavior           | Two functions (`sendNow` / `schedule`)          |
| Comment explains a workaround            | Keep why + issue link + removal trigger         |
| Deep nesting from null checks            | Guard clauses / optional chaining               |
| Two similar branches differ by a value   | Table or constant map instead of if-chain       |
| Formatter fights deliberate layout       | Formatter wins; rare exceptions lint-off + reason |

## Verification

- No touched function exceeds the complexity budget without a documented
  exception.
- Zero commented-out code and unused declarations in touched files
  (linter clean).
- Every input-dependent branch of the original is enumerated and preserved
  in the revision: each flag/parameter keeps its meaning and is never
  hardcoded to make a branch unreachable.
- Any prescribed renames/shapes appear verbatim in the revised module.
- Spot-check 5 comments: each answers "why".
- Formatter and linter pass in CI; no diff between formatted and committed
  code.

## Failure handling

- Legacy file cannot reach budgets: ratchet — do not worsen it; record the
  file in the debt register (`technical-debt`).
- Naming argument stalls: pick the clearer-for-a-stranger option and move
  on; renames are cheap with tooling.
- Complexity exception genuinely needed (table-driven parser, state
  machine): document why at the function and set a review reminder.

## Limitations

- Readability is partly cultural; conventions differ per language — the
  standards file and linter config are the tie-breakers.
- Metrics (cyclomatic, length) surface candidates, not verdicts; judgment
  on extraction stays human.
- Over-application fragments code: dozens of 3-line functions can read
  worse than one clear 15-line function.

## Completion criteria

- Names precise, functions single-level, guards before the happy path.
- Complexity within budget (or documented exception) for touched code.
- No dead code left in touched files; comments explain why only.
- Formatting fully tool-owned; CI green on lint/format checks.

## References

- ../../../standards/engineering-standards.md

```

## Task
Clean up `input/sync_subscriptions.py` using the clean-code skill. The
script works and runs nightly; the goal is readability and safety, not a
rewrite. Produce: (1) defect findings, each tied to a named clean-code
rule with the exact offending construct quoted from the file; (2) a
revised module; (3) verification notes. Keep the pricing rules and the
output record shape exactly as they are.

## Input

### File: input/sync_subscriptions.py
```
"""One-off script: pull subscriber updates from the CRM and write them out.

Runs nightly from cron. Kept simple on purpose.
"""

import json

import requests

CRM_URL = "https://crm.example.com/api/v2/subscribers"
PREMIUM_SEAT_PRICE = 12.0


def process(d, flag, timeout=30):
    out = []
    # fetch data
    resp = requests.get(CRM_URL, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()
    # loop over results
    i = 0
    for r in data["results"]:
        # increment counter
        i += 1
        if r["status"] == "active":
            if r["plan"] == "premium":
                if flag:
                    if r["seats"] > 5:
                        price = r["seats"] * 12.0
                        price = price - price * 0.10
                    else:
                        price = r["seats"] * 12.0
                else:
                    price = r["seats"] * 9.0
            else:
                price = r["seats"] * 4.0
        elif r["status"] == "trial":
            price = 0
        else:
            continue
        rec = {
            "id": r["id"],
            "email": r["email"],
            "monthly_price_usd": price,
            "synced": True,
        }
        out.append(rec)
    try:
        save(out)
    except:
        pass
    print("synced " + str(i))
    return out


# legacy v1 sync kept just in case
# def process_v1(d, flag):
#     rows = db.query("select * from subscribers where active = 1")
#     for row in rows:
#         db.execute("update subscribers set synced_at = now()", row["id"])
#     return rows


def save(recs):
    with open("synced_subscribers.json", "w") as f:
        json.dump(recs, f)

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Defect findings` — numbered D1, D2, ...; each finding names the
   clean-code rule violated (naming / single level of abstraction /
   guard clauses / why-not-what comments / dead code / error handling),
   quotes the exact construct from the input, and gives the fix in one
   line.
2. `## Revised module` — the full cleaned module in one ```python fence.
   It must rename the entry function to `sync_subscribers`, drop the
   unused parameter, use unit-bearing and predicate-style names (e.g.
   `timeout_s`, `is_premium`), flatten the nested pricing logic with
   guard clauses (early `continue`), delete dead code, and replace the
   bare except with error handling that either raises with context or
   is removed. Behavior and record shape stay identical.
3. `## Verification notes` — per-function complexity counts after the
   revision against the complexity budget, a one-line result of the
   5-comment "why" spot-check, and the lint/format gates that own
   style.

