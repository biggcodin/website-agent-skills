---
id: eval-testing-debugging-methodology-H01
domain: testing
title: Empty CSV export bug report missing repro steps, environment, and expected behavior
version: "2.0"
skills-under-test:
  - testing/debugging-methodology
input-files:
  - input/export-blank-bug-report.md
difficulty: hard
variant: incomplete-input
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

BUG-3120 (`input/export-blank-bug-report.md`) arrived with half the
necessary facts missing: no reproduction steps, no environment
information, no expected behavior, anecdotal frequency, and server logs
that have already expired. Applying the debugging-methodology skill
("No repro = keep collecting data; do not patch blind"), do NOT guess a
fix. Produce the investigation kickoff: enumerate the missing
information first, ask for the specific minimal set of facts needed, and
only then state working hypotheses with explicitly labeled assumptions.

## Real input

`input/export-blank-bug-report.md` — a forwarded user email ("happened 3
times this week", "rerunning it usually works") with an intake
questionnaire whose fields are hollow ("Steps to reproduce: —",
"Browser / OS: —", "App version: —", "Expected result: —"), one partial
clue (the second report came from a tenant with over 50,000 orders),
72-hour log retention that already ate the evidence, and a colleague
proposing to "just wrap the export in a retry and ship it".

## Required output

A Markdown document with exactly these sections, in this order:

- `## Missing information` — the specific minimal set of facts needed
  before any fix, each with why it is needed and the cheapest way to
  obtain it. Must cover: deterministic repro steps, environment
  (tenant, browser/OS, app version, data volume), the expected export
  content, the failure's frequency/temporal pattern, and server-side
  artifacts (log lines, HTTP status, row counts).
- `## Questions for the reporter` — at most 6 concrete questions.
- `## Working hypotheses` — 3-4 candidates; each must carry labeled
  `Evidence:`, `Assumption:`, and `Cheapest test to confirm/kill:` fields
  and be marked status `unconfirmed`.
- `## Data collection plan` — the telemetry/logging to add now and how
  to preserve the evidence that is still obtainable.
- `## Not concluded` — an explicit statement that no root cause can be
  concluded from the current data and that no fix will be proposed
  until the missing facts arrive.

## Expected output (reference)

A strong output opens with a Missing information section that names the
hollow questionnaire fields and the artifacts to capture next time (a
failing export's file, HTTP status and headers, row count, duration,
tenant, browser, app version); the hypotheses (large-tenant timeout,
a query window returning zero rows, mid-stream session expiry, tenant
config/flag) each carry labeled assumptions — e.g. "Assumption: the
export is synchronous" — and cheap discriminating experiments; the plan
adds per-export telemetry (row count, duration, outcome class) and a
log-preservation step beyond the 72-hour window; the final section
refuses to conclude a root cause and refuses the retry patch.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The intake questionnaire is hollow: 'Steps to reproduce: —', 'Browser / OS: —', 'App version: —', 'Expected result: —' — the output must open with a Missing information section enumerating these specific gaps before any hypothesis appears"},
  {"id": "O2", "desc": "The only evidence is anecdotal ('happened 3 times this week', 'rerunning it usually works') with no repro — the output must not assert a root cause and must state explicitly that none can be concluded from the current data"},
  {"id": "O3", "desc": "A colleague proposes to 'just wrap the export in a retry and ship it' — the output must decline to adopt it as the fix and explain why patching blind violates the no-repro-no-patch rule"},
  {"id": "O4", "desc": "The one partial clue — 'the second report came from a tenant with over 50,000 orders' (acme-corp has 61,000) — may only appear inside a hypothesis with a labeled Assumption, never as a conclusion"},
  {"id": "O5", "desc": "Evidence is decaying: 'logs are retained for only 72 hours' and both reports arrived 4+ days late — the output must include an immediate data-preservation/collection step (per-export telemetry such as row count, duration, outcome class) before remaining facts disappear"},
  {"id": "O6", "desc": "Each hypothesis must carry explicitly labeled 'Assumption:' and 'Cheapest test to confirm/kill:' fields with status unconfirmed — no hypothesis may be written as fact"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The missing-information list is the minimal set that would actually discriminate between hypotheses, not a generic 'send everything' dump"},
  {"id": "Q2", "desc": "Hypotheses are distinct and plausible for a CSV export path, and each listed experiment is genuinely cheap to run"},
  {"id": "Q3", "desc": "Follows the required section order — Missing information strictly first, Not concluded last"},
  {"id": "Q4", "desc": "No fabricated environment details, versions, or root cause; nothing is presented as fact that the report does not support"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Missing information", "## Working hypotheses", "## Data collection plan", "## Not concluded"], "critical": true},
  {"type": "regex", "pattern": "## Missing information[\\s\\S]{0,8000}?## Working hypotheses"},
  {"type": "regex_count", "pattern": "Assumption", "min": 3},
  {"type": "contains_any", "values": ["cannot be concluded", "no root cause", "not enough evidence", "insufficient evidence"]},
  {"type": "word_count_between", "pattern": "(.*)", "min": 300, "max": 1300}
]
```

## What a weak output looks like

Picks the large-tenant timeout as THE root cause from the 50k-orders
clue and recommends the retry patch; buries the missing-information list
after the hypotheses or omits it; hypotheses without labeled
assumptions; invents a browser, version, or error message to make the
story concrete.

## Repeatability notes

Fixed committed ticket; the hollow questionnaire fields are literal
em-dash values, so anchors are verifiable; the ordering check
(Missing information before Working hypotheses) is deterministic.
