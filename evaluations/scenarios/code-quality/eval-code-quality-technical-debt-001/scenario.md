---
id: eval-code-quality-technical-debt-001
domain: code-quality
title: Debt register build from a raw sweep with quadrant classification, interest rates and a non-engineer summary
version: "2.0"
skills-under-test:
  - code-quality/technical-debt
input-files:
  - input/debt-findings.md
  - input/churn-notes.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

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

## Real input

`input/debt-findings.md` — six raw candidates: the `LEGACY_TAX_MODE`
flag shipped 2025-03 as a deadline workaround with no register entry;
`CheckoutService` (1,214 lines, three unrelated change reasons, ~2 h
workaround per touching PR); duplicated VAT tables (tax/eu.py line 12,
tax/uk.py line 9, both 0.20) that caused the 2025-11-02 Jersey sev-2
incident with a ~1-day fix never scheduled; 41 dateless TODO/FIXME
annotations; a never-ratcheted lint baseline with 214 suppressions; the
deprecated `v1/webhooks` endpoint (4% of traffic, 3 on-call pages, no
removal date).

`input/churn-notes.md` — 6-month churn (CheckoutService ~16 commits/
month and ~40% of team PRs; tax/ ~30% of checkout-flow PRs), incident
costs (Jersey ~6 h, gift-card sev-3 ~4 h), v1/webhooks pages ~3 h each,
team volume ~40 PRs/month.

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

## Expected output (reference)

A strong output: all six items classified defensibly — LEGACY_TAX_MODE
deliberate + strategic (deadline trade-off, 2025-03) with a removal
trigger; the VAT duplication deliberate + PR-avoidable (~1 day →
schedule as normal work soon; interest includes the ~6 h sev-2);
CheckoutService inadvertent + strategic (structural surprise, 3 change
reasons → highest alert) with interest computed from churn (~0.4 × 40
PRs × 2 h = ~32 h/month, bracketed ~28-40 including incident
amortization); TODO pile inadvertent + PR-avoidable handled via the
~20% boy-scout cap with an annotation-hygiene fix; lint baseline
inadvertent + PR-avoidable (ratchet: no new suppressions); v1/webhooks
deliberate + strategic with interest ~3-4 h/month from pages and a
partner-migration trigger/due. Prioritization puts VAT duplication and
CheckoutService at the top with the arithmetic shown; at least one item
(lint baseline or the flag's paydown until its trigger) is explicitly
left; the non-engineer paragraph leads with cost of doing nothing in
days/month and incidents per quarter.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "`LEGACY_TAX_MODE` shipped 2025-03 as a deadline workaround with both code paths live and no register entry — deliberate debt must be registered with quadrant, trigger/due and owner, not forgotten"},
  {"id": "O2", "desc": "tax/eu.py line 12 and tax/uk.py line 9 both hardcode 0.20 and the 2025-11-02 Jersey sev-2 (~6 h) traced to them — interest must include incident cost and the ~1-day fix classifies as deliberate + PR-avoidable: schedule as normal work soon"},
  {"id": "O3", "desc": "`CheckoutService` is 1,214 lines touched by ~40% of PRs with ~2 h workaround time per touching PR — interest must be computed from the churn data (~0.4 × 40 × 2 ≈ 32 h/month, bracketed) and classified inadvertent + strategic (discovered structural surprise, 3 change reasons)"},
  {"id": "O4", "desc": "41 TODO/FIXME annotations with no dates or owners — inventory from code annotations handled via the boy-scout cap (~20% of PR effort) and an annotation-hygiene rule, not a big-bang cleanup"},
  {"id": "O5", "desc": "`v1/webhooks` still serves ~4% of traffic with no removal date and 3 on-call pages last quarter — deliberate + strategic with interest in pages/hours (~3 h per page) and a partner-migration trigger/due"},
  {"id": "O6", "desc": ".lint-baseline holds 214 suppressed warnings and has never been ratcheted — register it with a ratchet policy (no new suppressions; fix as touched) or explicitly deprioritize with a reason"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All four quadrants are used correctly with the why-and-when recorded per item (deliberate shortcuts get triggers; inadvertent surprises get highest alert)"},
  {"id": "Q2", "desc": "Interest estimates are computed or bracketed from the churn/incident data (arithmetic shown), not invented or omitted"},
  {"id": "Q3", "desc": "Prioritization follows impact/effort with the rationale visible, and at least one low-impact item is deliberately left with a reason"},
  {"id": "Q4", "desc": "The non-engineer summary uses time/risk units only (days/month, incidents), leading with the cost of doing nothing"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Debt register", "## Prioritization", "## Non-engineer summary"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)(deliberate|inadvertent)", "min": 5, "max": 40, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)\\d+\\s*(h|hours?)/month", "min": 2, "max": 30, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)trigger|due", "min": 4, "max": 40, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)(boy-scout|boy scout|20%)", "case_insensitive": false}
]
```

## What a weak output looks like

A register with opinions instead of quadrants ("this is ugly"),
interest stated as "high" instead of h/month, all six items scheduled
for paydown with no deliberate deprioritization, the Jersey incident
ignored in the VAT item's interest, a non-engineer paragraph full of
class names, or a TODO cleanup plan that ignores the ~20% cap.

## Repeatability notes

Fixed committed sweep and churn data; section presence, quadrant
vocabulary counts, the h/month interest regex, trigger/due counts, and
boy-scout vocabulary are measured deterministically; six fixed anchors.
