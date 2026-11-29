# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/technical-debt
```markdown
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

```

## Task
Turn the raw debt sweep into a managed debt register using the
technical-debt skill, with the churn and incident data as evidence.
Produce: register entries in the skill's exact field format for every
candidate (quadrant classification with the why-and-when, interest in
h/month computed or bracketed from the churn data, paydown estimate,
trigger/due, owner); a prioritization with computed impact/effort
rationale for the top items; at least one deliberate deprioritization
with its reason; and a one-paragraph non-engineer summary in time/risk
units. Where the sweep lacks data, bracket the interest instead of
inventing precision.

## Input

### File: input/debt-findings.md
```
# Debt candidate sweep — storefront team (2026-02-10)

Sources: grep of TODO/FIXME/HACK annotations, review follow-ups that
never became tickets, the lint baseline file, incident 2025-11-02, and
the feature-flag audit. Items below are raw and unclassified; nothing
here is currently in a debt register.

## Raw items

1. Feature flag `LEGACY_TAX_MODE`
   - Shipped 2025-03 as a deadline workaround for the UK launch.
   - Both tax code paths live in checkout; the flag is flipped per
     deployment. No register entry, no removal date, no trigger.
   - Owner: payments team.

2. `CheckoutService` (app/checkout/service.py, 1,214 lines)
   - Grew one payment-method branch per year; three unrelated change
     reasons spotted last quarter (promo codes, gift cards, tax modes).
   - Feature work keeps funneling through it; devs report ~2 h of
     workaround time per touching PR (thread #eng-checkout, January).

3. Duplicated VAT rate tables
   - tax/eu.py line 12 and tax/uk.py line 9 both hardcode 0.20.
   - 2025-11-02 incident: Jersey shipments were charged UK VAT because
     only one of the two tables was updated. Sev-2. Postmortem estimates
     the underlying fix (single shared table) at ~1 day; the review
     deferred it and it was never scheduled.

4. TODO/FIXME pile
   - 41 annotations with no dates and no owners (grep export attached to
     the sweep ticket).
   - Sample: "TODO: validate coupon window", "FIXME: races here under
     load?", "TODO: remove after UK launch" (launch was 11 months ago).

5. Lint baseline
   - .lint-baseline holds 214 suppressed warnings; the file has never
     been ratcheted, so new warnings cannot be distinguished from old.

6. Deprecated `v1/webhooks` endpoint
   - Still serves ~4% of traffic; 3 of last quarter's on-call pages
     traced to it. Kept "until partners migrate" with no removal date.

```

### File: input/churn-notes.md
```
# Churn + incident data (git and incident logs, 2025-08 → 2026-01)

## Churn

- app/checkout/service.py: 96 commits in 6 months (~16/month); touched
  by ~40% of the team's PRs.
- tax/: 14 commits in 6 months; touched by ~30% of the PRs that touch
  checkout flows.
- v1/webhooks handler: 2 commits (kept alive only); no active feature
  work depends on it beyond partner traffic.
- .lint-baseline: 1 commit since creation (added more suppressions).

## Incidents tied to debt items (H2 2025)

- 2025-11-02 Jersey VAT (sev-2, ~6 h including review and the refund
  run) — traced to the duplicated VAT tables.
- 2025-12-19 checkout gift-card failure (sev-3, ~4 h) — traced to a
  workaround branch inside CheckoutService.

## Volume

- Team PR volume: ~40 PRs/month.
- On-call: each v1/webhooks page plus triage averaged ~3 h last quarter.

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Debt register` — one entry per candidate (all six), each with
   the exact fields: ID / title, Location, Quadrant (one of the four:
   deliberate/inadvertent × PR-avoidable/strategic, with the why and
   when), Interest (h/month — computed or bracketed best/worst from the
   churn data), Paydown (effort + approach), Trigger / due, Owner.
2. `## Prioritization` — impact/effort ranking with the top three
   showing computed rationale (interest × blast radius × risk, using
   the churn numbers) and the approach per band (staged plan for
   high-impact/high-effort, schedule-now for cheap high-impact).
3. `## Deliberately left` — at least one item explicitly deprioritized
   with the reason (explicit deprioritization is a success), plus the
   boy-scout cap (~20% of PR effort) applied to the TODO pile.
4. `## Non-engineer summary` — one paragraph translating the plan into
   engineer-days/month and incident risk, no jargon or class names.

