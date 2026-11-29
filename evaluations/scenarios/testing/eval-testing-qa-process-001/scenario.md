---
id: eval-testing-qa-process-001
domain: testing
title: Overhauling a bypassed QA process with volume metrics, flat triage labels, and drifting staging
version: "2.0"
skills-under-test:
  - testing/qa-process
input-files:
  - input/qa-audit.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

## Task

ShopFast's QA process is bypassed and unmeasured (see
`input/qa-audit.md`). Applying the qa-process skill, produce a redesign
that fixes the definition-of-done gates, introduces a severity/priority
triage matrix for the sample backlog, replaces the volume metrics with
metrics that predict escapes, repairs the environment table, corrects
the automation pyramid, and introduces exploratory charters.

## Real input

`input/qa-audit.md` — a process audit: a 9-gate DoD including "full
regression suite green (~3h)" and "manual pass of all epics (~1h)" with
"14 of 20 PRs merged with gates unchecked last month"; four sample bugs
where data-loss BUG-1183 and footer-typo BUG-1207 both carry the label
"medium"; a dashboard of volume metrics ("test cases executed: 4,812
this sprint") alongside 22 of 87 defects found in production and 9 flaky
smoke runs of 300; staging "refreshed by hand from a production dump,
including real customer emails" with no owner; a 310/372/558
unit/integration/E2E inventory; and no exploratory sessions.

## Required output

A Markdown document with exactly these sections, in this order:

- `## DoD gates` — at most 5 gates, each objectively checkable, sized so
  the whole gate can run in under 15 minutes on a PR.
- `## Triage matrix` — a table `Ticket | Severity | Priority | Action`
  for the four sample bugs, plus one line stating who sets severity and
  who sets priority and the SLA for new defects.
- `## Metrics` — the escaped-defect rate, flake rate, and mean time to
  triage computed from the audit numbers, each against its target, and
  an explicit decision to retire the two volume metrics.
- `## Environments` — a table with purpose, owner, data policy, and
  refresh cadence per environment; staging must get an owner, a weekly
  refresh, and an anonymized data policy.
- `## Pyramid` — current vs target suite shares with the two corrective
  actions the skill prescribes.
- `## Exploratory charter` — one charter in the
  "Explore <area> with <resource> to discover <risk>" format, with the
  timebox.

## Expected output (reference)

A strong output shrinks the gate to roughly: unit/integration green on
the PR, E2E smoke green, review approved, no new blocker/major defects,
docs/flags updated — under 15 minutes; grades BUG-1183 as S1/P1
(hotfix) and BUG-1207 as S4/P3 (opportunistic) while separating
severity (impact, set by QA/engineering) from priority (fix order, set
by product), with both assigned within one business day; computes
escape rate 22/87 = 25% against the <10% falling target, flake rate
9/300 = 3% against <1% smoke / <2% overall, time-to-triage 6 days
against <1 day, and retires "test cases executed" and "tests written
per sprint"; gives staging a named owner, weekly refresh, and
anonymized prod-like data; shows current 25/30/45 vs target ~70/20/10
with actions (push E2E coverage down a level, budget unit refactor); and
writes a 60-90 minute charter such as "Explore subscription upgrades
with a state-transition tour to discover billing state bugs".

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The 9-gate DoD includes 'Full regression suite green (~3h)' and 'Manual pass of all epics (~1h)' and '14 of 20 PRs merged with gates unchecked last month' — output must shrink the gate to a short, enforceable list with an explicit under-15-minute budget"},
  {"id": "O2", "desc": "BUG-1183 (unrecoverable customer data loss) and BUG-1207 (footer typo 'Refound policy') both carry the label 'medium' — output must separate severity (impact) from priority (fix order) and re-grade them (S1/P1 vs S4/P3) in a matrix table"},
  {"id": "O3", "desc": "The dashboard reports volume metrics 'test cases executed: 4,812 this sprint' and 'tests written per sprint: 156' — output must retire them and compute escaped defect rate 22/87 = 25%, flake rate 9/300 = 3%, and time-to-triage 6 days against the skill's targets"},
  {"id": "O4", "desc": "Staging is 'refreshed by hand from a production dump, including real customer emails' and 'refreshed when someone remembers' with no owner — output must assign a named owner, a weekly refresh cadence, and an anonymized data policy"},
  {"id": "O5", "desc": "Inventory of '310 unit, 372 integration, 558 E2E' inverts the ~70/20/10 pyramid — output must show current vs target shares and the corrective actions (push E2E coverage down a level; budget refactor time for unit depth)"},
  {"id": "O6", "desc": "'No exploratory sessions; testers click around before a release' — output must propose a charter in the 'Explore <area> with <resource> to discover <risk>' format with a 60-90 minute timebox"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every gate and criterion is objectively checkable (binary or numeric), not adjectival"},
  {"id": "Q2", "desc": "Severity/priority grades are defensible against the skill's matrix and consistent across all four sample bugs"},
  {"id": "Q3", "desc": "Computed metric values are arithmetically correct from the audit numbers"},
  {"id": "Q4", "desc": "The redesign is proportionate to a 2-QA/11-dev team (no process theater; each element has an owner or cadence)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## DoD gates", "## Triage matrix", "## Metrics", "## Environments", "## Exploratory charter"], "critical": true},
  {"type": "regex_count", "pattern": "\\|\\s*BUG-\\d+", "min": 4},
  {"type": "regex", "pattern": "Explore .{1,80} with .{1,80} to discover"},
  {"type": "regex_count", "pattern": "\\bS[1-4]\\b", "min": 3},
  {"type": "word_count_between", "pattern": "(.*)", "min": 400, "max": 1500}
]
```

## What a weak output looks like

Keeps most of the 9 gates "because compliance", re-grades nothing (or
grades by opinion without the S/P split), keeps the volume metrics next
to the new ones "for continuity", leaves staging data policy as-is, and
writes a charter that names an area but no resource or risk.

## Repeatability notes

Fixed committed audit; anchors quote exact strings; the triage-table,
charter-format, and S-vocabulary checks are deterministic.
