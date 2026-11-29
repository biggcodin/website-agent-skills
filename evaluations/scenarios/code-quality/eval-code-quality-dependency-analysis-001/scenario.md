---
id: eval-code-quality-dependency-analysis-001
domain: code-quality
title: Risk-scored supply-chain audit of a npm manifest with a high CVE, GPL license and floating range
version: "2.0"
skills-under-test:
  - code-quality/dependency-analysis
input-files:
  - input/package.json
  - input/audit-evidence.md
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

Audit the dependencies of `storefront-web` using the dependency-analysis
skill, with the evidence pack provided (registry dates, npm ls summary,
npm audit output, usage grep, lockfile note). Produce: a dated inventory
snapshot; a risk score for every direct dependency on the 0-2 x 5-axis
rubric with an action per dependency; removal candidates with how each
removal will be verified; a major-version upgrade ladder for the CVE-
carrying dependency; and the license plus lockfile findings. Do not run
tools — the evidence pack is the source of truth.

## Real input

`input/package.json` — 7 runtime + 2 dev direct dependencies, including
`old-soap-client ^1.4.0` (CVE via its transitive tree), `moment-business-
days ^1.5.0` (dormant wrapper), `image-sharp-magic ^3.2.1` (GPL-3.0),
`string-left-pad ^1.0.3`, `fancy-widgets: "latest"`, and dev-only
`test-data-factory ^0.9.0`.

`input/audit-evidence.md` — the snapshot: 412 transitive packages, 2
duplicated versions, last-release table (moment-business-days dormant
since 2022-03; old-soap-client 16 months stale with 23 open bugs), the
npm audit excerpt (`xml-crypto <2.1.1` high, reachable only through
old-soap-client, no fix in the 1.x line), usage counts per package, and
the note that fancy-widgets was added with a floating range and no
lockfile update.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Inventory snapshot (2026-02-12)` — direct count (9), transitive
   count (412), duplicated versions (2), and the date; one line stating
   what changed vs nothing prior (first audit).
2. `## Risk scores` — one line per direct dependency (all 9), in this
   exact field format:
   `pkg@range — Maint n/2 · CVE n/2 · Transitive n/2 · License n/2 ·
   Usage n/2 → Total n/10 — action`.
3. `## Removal candidates` — each candidate, its evidence, and the
   verification method: remove the manifest entry only after a green
   build + test run, not grep.
4. `## Upgrade ladder` — for old-soap-client: rung-by-rung v1 → v2 → v3
   plan, one major per PR, green rung before the next, migration-guide
   and call-site notes; pin/patch-fork only as last resort.
5. `## License and lockfile findings` — the GPL-3.0 disposition and the
   floating-range/lockfile fix.

## Expected output (reference)

A strong output: scores all 9 direct deps on the five axes with honest
numbers (e.g. old-soap-client Maint 2 + CVE 2 + Transitive 2 = ≥ 4 →
upgrade now; moment-business-days Maint 2 + Transitive 2 + Usage 1 = ≥ 4
→ replace with Intl.DateTimeFormat plus a small holiday helper because
the used surface is one call; image-sharp-magic License 2 → license
finding; string-left-pad ~3 → replace with String.prototype.padStart
per the scoring example; test-data-factory unused → removal candidate
verified by build + tests; eslint/express/lodash.merge/fancy-widgets
kept with reasons). The ladder plans v1 → v2 → v3 one major per PR with
green rungs and names the CVE rung where the fix lands. License section
records the GPL-3.0 call for 3 runtime modules; lockfile section pins
the range and ships the lockfile in the same PR.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "`moment-business-days ^1.5.0` — dormant since 2022-03, drags 58 transitive packages (moment + lodash), used in exactly 1 module for holiday-aware formatting — scores >= 4 and the action is stdlib replacement (Intl + a small holiday helper), not a major-version chase"},
  {"id": "O2", "desc": "`old-soap-client ^1.4.0` pulls `xml-crypto <2.1.1` (high CVE) with no fix reachable in the 1.x line — the plan must be the upgrade path first (v1 → v2 → v3 ladder, one major per PR, green rungs), pin/patch-fork only as last resort"},
  {"id": "O3", "desc": "`image-sharp-magic ^3.2.1` is GPL-3.0 — outside the MIT/Apache-2.0/BSD/ISC allowlist — a license finding in 3 runtime modules that must be recorded with a disposition"},
  {"id": "O4", "desc": "`fancy-widgets: \"latest\"` is a floating range and its 2026-02-05 PR skipped the lockfile update — builds are not reproducible; the fix pins the range and ships the lockfile in the same PR"},
  {"id": "O5", "desc": "`test-data-factory ^0.9.0` — depcheck reports unused with zero imports — a removal candidate that must be verified by a green build + test run, not grep"},
  {"id": "O6", "desc": "`string-left-pad ^1.0.3` — dormant micro-utility used for one pad call in one legacy file — scores ~3 and the scoring-example action is replace with `String.prototype.padStart`"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All 9 direct dependencies are scored on all five axes with defensible numbers drawn from the evidence pack (no invented dates or CVEs)"},
  {"id": "Q2", "desc": "Actions follow the rules: act at >= 4 with a ticketed action, keep/monitor below it, and stdlib replacement only where the used surface is genuinely small"},
  {"id": "Q3", "desc": "The upgrade ladder never skips majors and gates each rung on a green build/contract check; the CVE rung is identified"},
  {"id": "Q4", "desc": "Removal verification is build+test based and the license/lockfile dispositions are concrete (who does what)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["Inventory snapshot", "Risk scores", "Removal candidates", "Upgrade ladder"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "Maint[:\\s]+\\d/2", "min": 7, "max": 20, "case_insensitive": false},
  {"type": "regex_count", "pattern": "Total[:\\s]+\\d+/10", "min": 7, "max": 20, "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)(one major per PR|green before the next rung|per-rung)", "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(build \\+ test|build and test|green build)", "min": 1, "max": 20, "case_insensitive": false}
]
```

## What a weak output looks like

Scoring only the "scary" packages and skipping quiet ones; a CVE
response that pins/forks before trying the upgrade path; an upgrade plan
that jumps 1.x → v3 in one PR; recommending removal of test-data-factory
based on grep alone; missing the GPL-3.0 finding; leaving `"latest"`
unaddressed; a snapshot without a date or transitive counts.

## Repeatability notes

Fixed committed manifest and evidence pack; section presence, the
per-axis score line format (`Maint n/2`, `Total n/10` counts), ladder
vocabulary, and build-verification vocabulary are measured
deterministically; six fixed anchors.
