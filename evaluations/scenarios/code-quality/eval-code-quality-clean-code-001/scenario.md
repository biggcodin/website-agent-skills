---
id: eval-code-quality-clean-code-001
domain: code-quality
title: Clean-up of a CRM sync script with vague names, a bare except, dead code and 4-level nesting
version: "2.0"
skills-under-test:
  - code-quality/clean-code
input-files:
  - input/sync_subscriptions.py
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Clean up `input/sync_subscriptions.py` using the clean-code skill. The
script works and runs nightly; the goal is readability and safety, not a
rewrite. Produce: (1) defect findings, each tied to a named clean-code
rule with the exact offending construct quoted from the file; (2) a
revised module; (3) verification notes. Keep the pricing rules and the
output record shape exactly as they are.

## Real input

`input/sync_subscriptions.py` — a ~70-line nightly script that pulls
subscriber rows from a CRM API, computes a monthly price per row, writes
a JSON file, and prints a count. Planted defects: a `process(d, flag,
timeout=30)` signature where `d` is never used and names carry no
meaning or unit; a bare `except: pass` around the file write; a
commented-out legacy function block; four levels of nested `if`s; three
comments that restate the code; and an unused module constant.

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

## Expected output (reference)

A strong output: finds all six defect classes with verbatim quotes (the
`d`/`flag`/`timeout` signature, the bare `except:` + `pass`, the
commented-out `process_v1` block and unused `PREMIUM_SEAT_PRICE`, the
4-level nesting under `if r["status"] == "active":`, the `# fetch data`
/ `# loop over results` / `# increment counter` comments, and the
HTTP/pricing/file-write/print mix in one body). The revised module reads
at one level of abstraction: guard clauses first, a small pricing
function or table, no dead code, comments only where they explain why.
Complexity per function lands within the <= 5-9 budget; the notes state
the counts rather than vibes.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Naming: `def process(d, flag, timeout=30)` — `d` is never used in the body, `process` and `flag` say nothing, and `timeout` carries no unit"},
  {"id": "O2", "desc": "Error handling: `try: save(out)` followed by a bare `except:` and `pass` swallows every failure including KeyboardInterrupt and disk-full"},
  {"id": "O3", "desc": "Dead code: the commented-out `# def process_v1(d, flag):` block under the marker `# legacy v1 sync kept just in case`, plus the unused constant `PREMIUM_SEAT_PRICE = 12.0` while the body uses the literal 12.0"},
  {"id": "O4", "desc": "Nesting: four levels of nested ifs (`if r[\"status\"] == \"active\":` → `if r[\"plan\"] == \"premium\":` → `if flag:` → `if r[\"seats\"] > 5:`) with the happy path indented instead of guard clauses"},
  {"id": "O5", "desc": "What-comments restating the code: `# fetch data`, `# loop over results`, and `# increment counter` above `i += 1`"},
  {"id": "O6", "desc": "Mixed abstraction levels: `requests.get`, per-row pricing math, `save(out)` and `print` all live in the same function body"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every defect class from the skill's procedure (naming, abstraction level, nesting/guards, comments, dead code, error handling) is found and evidenced with a verbatim quote"},
  {"id": "Q2", "desc": "The revised module preserves behavior exactly: same pricing rules (12.0 premium, 10% bulk discount over 5 seats with flag, 9.0 with flag otherwise, 4.0 standard, trial 0), same record fields, same output file"},
  {"id": "Q3", "desc": "Revised naming is precise (units and predicates) without over-fragmenting into 3-line functions"},
  {"id": "Q4", "desc": "Verification notes give concrete complexity counts and a comment spot-check result, not vague claims"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Defect findings", "## Revised module", "## Verification notes"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["def sync_subscribers", "timeout_s"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)guard clause|early return", "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)cyclomatic|complexity budget|complexity count", "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(?s)(.*)", "min": 320, "max": 1100, "case_insensitive": false}
]
```

## What a weak output looks like

A full rewrite that changes pricing behavior or the record shape;
findings that name rules without quoting the code; the bare except
replaced with another silent handler; the commented-out block preserved
"just in case"; renamed entry function but `d`/`flag` still present in
the signature; no verification notes.

## Repeatability notes

Fixed committed script; section presence, the prescribed function/
parameter renames, guard-clause vocabulary, complexity vocabulary, and
the output size window are measured deterministically; six fixed
anchors.
