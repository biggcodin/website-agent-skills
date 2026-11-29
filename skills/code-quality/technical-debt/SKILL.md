---
name: technical-debt
description: >-
  Manages technical debt deliberately: inventory and quadrant classification
  (deliberate vs inadvertent, PR-avoidable vs strategic), interest-rate
  estimation, debt register format, impact/effort paydown prioritization,
  boy-scout rule limits, and communicating debt to non-engineers. Use when
  tracking, prioritizing, or reporting technical debt.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: technical-debt, prioritization, register, communication
  related: refactoring, software-architecture, clean-code, code-review, documentation-practices
---

# Technical Debt Management

Treats technical debt as a managed portfolio: inventory it, classify it,
estimate what it costs per month, prioritize paydown by return, and explain
it to non-engineers in their units — time and risk.

## When to use

- Building or refreshing a debt register for a team or codebase.
- Deciding what debt to pay down this quarter and what to leave.
- Explaining to product or leadership why refactor time buys speed later.
- A "quick workaround" just shipped and must be recorded, not forgotten.

## When not to use

- Fixing the debt item itself — use `refactoring` or `clean-code`.
- Architecture-level restructuring decisions — use `software-architecture`.
- One-off style fixes — not every wart is debt worth tracking.

## Prerequisites

- Backlog/ticketing system to hold the debt register.
- Change history (which areas churn) and incident/revert logs.
- Standards: ../../../standards/engineering-standards.md.

## Procedure

1. **Inventory debt.** Collect candidates from four sources: code
   annotations (TODO/FIXME/HACK with dates), review findings deferred to
   follow-ups, lint/complexity baselines, and known workarounds (flags,
   duplicated data, manual steps). One line per item: what, where, when
   introduced, why.
2. **Classify each item on the quadrant:**
   - *Deliberate + PR-avoidable*: known shortcut taken for a deadline,
     cheap to fix inline (~<= 1 day) → schedule as normal work soon.
   - *Deliberate + strategic*: conscious trade-off needing planned
     investment → register with owner and trigger condition.
   - *Inadvertent + PR-avoidable*: "didn't know better" items found by
     linters/reviews → fix via boy-scout rule as touched.
   - *Inadvertent + strategic*: discovered structural surprises (hidden
     coupling, untested core) → highest alert; they compound silently;
     assess with `software-architecture`.
3. **Estimate the interest rate.** Measure the recurring cost per item:
   extra hours per touching PR, incident frequency caused, debugging and
   onboarding time, blocked refactors. Interest = hours/month today — ask
   the people who touch it, and check git churn (commits/month on the
   files involved).
4. **Write register entries** (format below) — one row per item, no
   essays.
5. **Prioritize paydown by impact / effort.** Impact = interest rate x
   blast radius (features/teams touching it) x risk (incident chance).
   Pay high-impact/low-effort first; high-impact/high-effort gets a staged
   plan (expand-contract); low-impact items are left alone *deliberately*.
6. **Cap boy-scout fixes.** In normal PRs, improve what you touch up to
   ~20% of the PR's effort — never let "while I'm here" become an
   unreviewable PR. Bigger findings go to the register, not scope creep.
7. **Communicate in non-engineer units.** Translate interest to "% slower
   feature delivery", "N engineer-days/month", "release risk (X incidents
   last quarter traced to Y)". Never lead with class names or jargon; lead
   with the cost of doing nothing.
8. **Review the register quarterly.** Recompute interest (it decays or
   compounds), close paid items, retire items whose area was deleted.

### Debt register entry format

| Field         | Example                                          |
|---------------|--------------------------------------------------|
| ID / title    | DEBT-014: Orders UI reads/writes DB directly     |
| Location      | `ui/orders/*.tsx`, 14 files                      |
| Quadrant      | Deliberate + strategic (MVP deadline, 2024-03)   |
| Interest      | ~6 h/month; 2 incidents from schema drift        |
| Paydown       | 8-10 days via expand-contract behind orders API  |
| Trigger / due | Before multi-tenant rollout (Q3)                 |
| Owner         | @name                                            |

### Worked example: interest rate

`LegacyCart` is touched by ~40% of PRs; each touching PR spends ~1.5 h
extra on workarounds; it caused 1 production incident last quarter (~30 h
including review). Interest = 0.4 x 40 PRs/month x 1.5 h + ~10 h amortized
= **~34 h/month**. A 12-day paydown repays in ~2.5 months → strong
candidate; a cosmetic item costing 1 h/month can wait.

## Decision guidance

| Situation                                    | Action                                          |
|----------------------------------------------|-------------------------------------------------|
| Debt in an area about to receive a feature   | Pay down first — cheap window beats later       |
| Interest ~0 (dead code, cold path)           | Register it; deprioritize explicitly            |
| Deadline forces deliberate debt              | Write the entry at the same time as the shortcut, with trigger |
| Debt blocks tests entirely                   | Characterization tests + staged refactor        |
| Leadership asks "why refactor now"           | Present interest/month vs paydown cost          |
| Boy-scout fix ballooning                     | Cut at ~20%; register the rest                  |

## Verification

- Register covers all four quadrants, with an interest estimate per item.
- Every deliberate debt taken this quarter has an entry written within a
  week.
- Top-3 paydown items show computed impact/effort rationale.
- A non-engineer summary exists: one paragraph in time/risk units.
- Quarterly review happened; stale items closed or re-estimated.

## Failure handling

- Interest cannot be measured precisely: bracket it (best/worst-case hours
  per month) — a range still ranks items.
- Paydown stalls repeatedly: split the item into expand/migrate/contract
  stages so progress ships incrementally (see `refactoring`).
- Register becomes a graveyard: cap active items (~20) and force closure
  of items untouched for two quarters.

## Limitations

- Interest estimates are judgments anchored in data (churn, incidents),
  not measurements; re-estimate after organizational or product shifts.
- Some debt is chosen rationally and should never be paid — explicit
  deprioritization is a success, not a failure.
- Debt metrics must not become performance targets (items closed) — that
  incentivizes cosmetic paydown.

## Completion criteria

- Register current (<= 1 quarter old), items classified with interest
  ranges.
- Quarterly paydown plan derived from impact/effort, with owners.
- Non-engineer communication delivered for the quarter's plan.
- All deliberate shortcuts shipped this quarter are registered.

## References

- ../../../standards/engineering-standards.md
