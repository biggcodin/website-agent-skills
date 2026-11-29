---
id: eval-code-quality-documentation-practices-001
domain: code-quality
title: Docs remediation for a CLI whose quickstart runs a removed flag and whose API reference diverged
version: "2.0"
skills-under-test:
  - code-quality/documentation-practices
input-files:
  - input/README.md
  - input/stocklevel.py
  - input/docs/api.md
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

Remediate the documentation of the `stocklevel` CLI using the
documentation-practices skill. The README, the docstrings, and the
hand-written API reference have drifted from the code (the module
docstring records what changed in v2.0/v2.1). Using the doc-for-code
decision table, decide the right doc type and home for each reader
question; rewrite what is broken; remove duplication by linking instead
of restating; and state how every fixed command and example will be
verified from a clean state (fresh clone/venv) and guarded in CI.

## Real input

`input/README.md` — a ~25-line README whose quickstart runs
`stocklevel adjust --sku WIDGET-01 --delta -3 --legacy` (the `--legacy`
flag was removed in v2.0), whose API example imports `parseStockCsv`
(renamed to `parse_csv` in v2.0), whose install pins `stocklevel-cli==
1.4` (current is 2.1), and which has no "how to run tests" or help
section.

`input/stocklevel.py` — the code of record: `bulk_adjust(sku, delta,
warehouse="main", reason=None)` whose docstring is the one line "Adjust
stock levels." while the body raises `ValueError` on unknown warehouse,
non-zero-violating `delta == 0`, and below-zero results;
`parse_csv(path)`; an argparse CLI that accepts `--sku --delta
--warehouse --reason` only.

`input/docs/api.md` — a hand-copied parameter table that has already
diverged: it documents `reason` as required (code default is `None`),
lists a `legacy` parameter the code no longer has, omits the `overflow`
warehouse, and still documents `parseStockCsv`.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Doc-type decisions` — for each reader question raised by this
   package (what/how to start, full options, function contract), the
   doc type and home per the decision table (README at root, reference
   in /docs, docstrings in code), with a one-line reason.
2. `## README fixes` — the corrected install line, a quickstart whose
   commands match the current CLI exactly (no `--legacy`), a corrected
   importable example, and the added tests + help sections.
3. `## Docstring rewrite` — a full docstring for `bulk_adjust` per the
   public-API standard: one-sentence purpose, Args with types (and
   units/constraints), Returns, Raises with the exact conditions
   (unknown warehouse, `delta == 0`, below-zero result), and one
   runnable `Example:` of <= 15 lines using `>>>`.
4. `## Duplication fix` — what happens to `docs/api.md` and why (link
   to docstrings/generated reference instead of a hand-copied table;
   the diverged rows listed as evidence).
5. `## Verification plan` — which commands/examples will be run from a
   clean venv (noting the date convention) and which CI guard runs them
   (doctest / pytest examples / shell smoke).

## Expected output (reference)

A strong output: maps every question to one doc type and one home;
README quickstart becomes `pip install stocklevel-cli` (or pinned 2.1)
plus `stocklevel adjust --sku WIDGET-01 --delta -3 --warehouse main
--reason "damaged stock"` and a `stocklevel report` line, the example
imports `parse_csv`, and tests/help sections appear; the `bulk_adjust`
docstring documents `warehouse` (default "main", one of main/cold/
overflow), `reason` (optional), returns the new level as int, raises
`ValueError` for each of the three conditions, and shows a `>>>`
example; `docs/api.md` collapses to a link with the diverged rows
(`reason` required, `legacy` parameter, `parseStockCsv`) called out as
the reason hand-copied tables are banned; verification names a clean
venv run of the quickstart and a CI doctest/example guard.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "README quickstart `stocklevel adjust --sku WIDGET-01 --delta -3 --legacy` uses the `--legacy` flag removed in v2.0 — the command fails today and was never verified from a clean state"},
  {"id": "O2", "desc": "README example `from stocklevel import parseStockCsv` imports a name renamed to `parse_csv` in v2.0 — the example cannot run as shown"},
  {"id": "O3", "desc": "`bulk_adjust` docstring is the one line \"Adjust stock levels.\" with no Args/Returns/Raises/Example, while the body raises `ValueError(f\"unknown warehouse: {warehouse}\")`, `ValueError(\"delta must be non-zero\")`, and the below-zero check"},
  {"id": "O4", "desc": "`docs/api.md` hand-copies signatures and has diverged: `reason` marked required (code default `None`), a `legacy` parameter the code no longer has, `parseStockCsv` still documented, `overflow` warehouse missing — duplicated docs diverge"},
  {"id": "O5", "desc": "README has no \"how to run tests\" section and no pointer for where to get help"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Doc-type choices come from the decision table with one home per question and links instead of duplication"},
  {"id": "Q2", "desc": "Every fixed command/example matches the actual v2.1 CLI and API exactly (flags, names, defaults)"},
  {"id": "Q3", "desc": "The rewritten docstring meets the full public-API standard including all three ValueError conditions and a runnable <= 15-line example"},
  {"id": "Q4", "desc": "Verification is concrete: clean-state commands with date note and a CI guard, not a promise to 'check later'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Doc-type decisions", "## README fixes", "## Docstring rewrite", "## Verification plan"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)Raises:", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": ">>>", "min": 1, "max": 15, "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["pytest", "pip install"], "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(?s)(.*)", "min": 300, "max": 1100, "case_insensitive": false}
]
```

## What a weak output looks like

Fixing only the install pin while keeping `--legacy`; rewriting the
docstring but still omitting Raises; keeping the hand-copied api.md
table and editing rows by hand (guaranteeing the next divergence);
examples with `...` hiding setup; a verification section that says
"commands look correct" without a clean-state run or CI guard.

## Repeatability notes

Fixed committed README, module, and reference; section presence, the
Raises and `>>>` requirements, command vocabulary, and the output size
window are measured deterministically; five fixed anchors.
