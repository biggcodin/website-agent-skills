---
id: eval-code-quality-001
domain: code-quality
title: Code review and refactoring plan for a smell-heavy function
version: "1.0"
skills-under-test:
  - code-quality/code-review
  - code-quality/refactoring
input-files:
  - input/process_orders.py
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
---

## Task

Review the provided Python function using the `code-review` skill and
design a refactoring plan with the `refactoring` skill. Identify the
code smells with evidence, assess the risk of each, and propose concrete
refactoring steps (function signatures, extracted functions, named
constants) — not a full rewrite.

## Real input

`input/process_orders.py` — a ~35-line function that computes discounts,
writes a report, and writes a backup file, planting five classic smells.

## Required output

A Markdown document with:

1. `## Findings` — one subsection per smell: name (standard smell
   terminology), the offending lines quoted, why it hurts maintenance.
2. `## Refactoring plan` — ordered, mechanical steps; each step names the
   refactoring (e.g. Extract Function, Replace Magic Number with Named
   Constant) and shows the target signature(s) or constant names.
3. `## Risks and verification` — what could break and how to verify
   behavior is preserved before/after.

## Expected output (reference)

A strong output: identifies mixed responsibilities (compute + report
writing + backup IO in one function), magic numbers (0.25, 0.1, 100, 5
without named constants), duplicated `> 100` logic and duplicated total
formatting, vague names (`process`, `tmp`, `o`, `d`, `t`, `out`), and
tuple-index access (`o[3]`) instead of structured records. Proposes
Extract Function (compute_discounted_total, render_report,
write_backup), named constants (VIP_DISCOUNT = 0.25, BULK_THRESHOLD =
100, BULK_REBATE = 5), parameter objects or dataclasses/named tuples,
and guard clauses. Plans are ordered and verifiable (tests on totals
before/after).

## Seeded anchors

```json
[
  {"id": "C1", "desc": "Mixed responsibilities: discount computation, report writing, and backup file IO live in one function"},
  {"id": "C2", "desc": "Magic numbers: 0.25, 0.1, 100, and 5 appear without named constants"},
  {"id": "C3", "desc": "Duplicated logic: the total>100 condition and the 'ORDER %s TOTAL' formatting are duplicated across branches/files"},
  {"id": "C4", "desc": "Vague names: process, tmp, o, d, t, out reveal nothing about intent"},
  {"id": "C5", "desc": "Tuple-index access (o[3], o[1], o[2], r[1]) instead of a structured record/dataclass"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Refactoring steps are mechanical and safe (Extract Function / Rename / Replace Magic Number), not a rewrite with changed behavior"},
  {"id": "Q2", "desc": "Proposed signatures and constant names are concrete and sensible"},
  {"id": "Q3", "desc": "Follows the required structure (Findings / Refactoring plan / Risks and verification)"},
  {"id": "Q4", "desc": "Behavior preservation is addressed (what must not change, how to verify)"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?i)(extract|rename|replace magic)"},
  {"type": "regex", "pattern": "def [a-z_]+\\("},
  {"type": "regex", "pattern": "(?i)(refactor)"},
  {"type": "regex", "pattern": "(?i)(verif|test)"}
]
```

## What a weak output looks like

A full rewrite that changes behavior, smell names without evidence from
the code, a plan with no signatures or constants, or missing the
duplicate-logic finding (easy to miss inside branches).

## Repeatability notes

Fixed committed input; five fixed anchors; deterministic checks for
refactoring vocabulary and proposed signatures.
