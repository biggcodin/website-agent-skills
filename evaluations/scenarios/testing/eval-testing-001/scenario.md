---
id: eval-testing-001
domain: testing
title: Test plan coverage for a discount function with planted edge cases
version: "1.0"
skills-under-test:
  - testing/test-planning
  - testing/unit-integration-testing
input-files:
  - input/discount-spec.md
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Produce a test plan and concrete test cases for the `calculate_discount`
function in the spec, applying the `test-planning` skill (scope, risk,
coverage model) and the test-case practices from the
`unit-integration-testing` skill. Cover the boundaries, the discount
stacking rule, error paths, and rounding.

## Real input

`input/discount-spec.md` — a precise specification of
`calculate_discount(price, tier, coupon)`: validity ranges, three tiers,
two coupon codes, a 15% combined-discount cap, and half-up rounding to
two decimals.

## Required output

A Markdown document with:

1. `## Scope and risks` — what is in scope for unit testing, the riskiest
   behaviors (where money math can go wrong).
2. `## Test cases` — a table with columns `ID | Input (price, tier,
   coupon) | Expected result | Category`; IDs formatted `TC-01`...;
   at least 10 cases.
3. `## Coverage rationale` — which equivalence classes and boundaries
   the cases cover, and any case deliberately left out.

## Expected output (reference)

A strong output includes: valid lower/upper boundary prices (0.01,
10000.00) and the two invalid sides (0, 10000.01 -> ValueError); each
valid tier and one invalid tier; the stacking cap case (premium 25% +
SAVE10 = 35% -> capped at 15%); an unknown coupon error; a rounding
check where half-up matters (e.g. price 99.995 with 10% -> 89.99 vs
89.995...); and a no-discount baseline. Cases are tabular with expected
results computed correctly from the spec.

## Seeded anchors

```json
[
  {"id": "T1", "desc": "Price boundaries: valid 0.01 and 10000.00, invalid 0 and 10000.01 must raise ValueError"},
  {"id": "T2", "desc": "Tier coverage: all three valid tiers plus an invalid tier (e.g. 'gold') raising ValueError"},
  {"id": "T3", "desc": "Stacking cap: premium (25%) + SAVE10 (10%) = 35% must be capped to 15% total discount"},
  {"id": "T4", "desc": "Unknown coupon code must raise ValueError"},
  {"id": "T5", "desc": "Rounding: a case where half-up rounding to 2 decimals changes the result (e.g. a .xx5 intermediate value)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Expected results are computed correctly from the spec (no arithmetic mistakes)"},
  {"id": "Q2", "desc": "Cases are organized by category (happy path, boundary, error, rounding) with a coverage rationale"},
  {"id": "Q3", "desc": "Follows the required structure (Scope and risks / Test cases / Coverage rationale) and the TC-xx ID format"},
  {"id": "Q4", "desc": "No redundant duplicate cases; each case tests a distinct behavior"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "TC-\\d+"},
  {"type": "regex", "pattern": "(?i)boundar"},
  {"type": "regex_count", "pattern": "\\|\\s*TC-", "min": 10, "max": 40},
  {"type": "regex", "pattern": "(?i)(equivalence|coverage)"}
]
```

## What a weak output looks like

Only happy-path cases, a cap case computed from the uncapped discount
(a very common mistake: applying 35% instead of the 15% cap), boundaries
tested only from the inside (missing the invalid side), or a list of
assertions with no expected values.

## Repeatability notes

Fixed committed spec; five fixed anchors; the harness deterministically
checks tabular TC coverage and boundary language.
