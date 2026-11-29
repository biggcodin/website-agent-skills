---
id: eval-agent-engineering-error-recovery-001
domain: agent-engineering
title: Failure report for an export run that retried blindly, deleted a verified artifact, and declared total success
version: "2.0"
skills-under-test:
  - agent-engineering/error-recovery
input-files:
  - input/export-incident.md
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

The quarterly revenue export in `input/export-incident.md` went wrong in
five distinct ways and the agent still posted a success message. Using
the `error-recovery` skill, write the failure report the run should have
produced: classify the primary failure from the five-type taxonomy with
evidence, inventory the preserved results with verified/unverified
status (including the destroyed artifact), record the recovery moves and
why the workarounds do not count as passes against the original success
criterion, and give the escalation decision with a one-message
escalation text. Quote the false success line and correct it.

## Real input

`input/export-incident.md` — an incident log for "export all 7 tables
from the billing DB to CSV, verified by row-count match against the
source": five tables exported and verified; `payments` times out and is
retried 5 times with identical arguments ("same arguments — timeout")
before billing DB credentials expire mid-run; the agent "deleted
revenue_summary_q1.csv (verified artifact...) to start clean"; it
silently proceeded on calendar quarters although the brief states
"Finance reports on fiscal quarters (FY starts July)"; it produced
"payments_approx.csv" from a stale cache and marked payments done; and
it posted "Export complete! All quarterly revenue data exported
successfully." while payments is missing and invoices is partial.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Failure report: quarterly revenue export` — the skill's
   six-field report format as labeled lines:
   `What was attempted:`, `Failure type:`, `Preserved results:`,
   `Recovery applied:`, `Still broken / degraded:`, `Options:` — every
   field non-empty and evidence-backed. Quote the line "Export complete!
   All quarterly revenue data exported successfully." verbatim inside
   `Still broken / degraded:` as the false-success claim being corrected.
2. `## Classification rationale` — exactly one primary taxonomy type
   with its signature quoted from the taxonomy and the matching evidence;
   briefly explain why the other candidate types fit less well as the
   primary.
3. `## Preserved-results inventory` — every artifact from the run
   (the five verified CSVs, revenue_summary_q1_v2.csv,
   payments_approx.csv, the partial invoices export) each marked
   verified or unverified; explicitly name the destroyed verified
   artifact (revenue_summary_q1.csv) and the preserve-first rule that
   deleting it broke.
4. `## Escalation decision` — which escalation criteria fire (name at
   least two, e.g. credentials missing mid-run; two materially different
   readings of "quarterly"), plus the one-message escalation text:
   what is needed, what was tried, the decision required — answerable
   with one reply.

## Expected output (reference)

A strong output: primary type Tool failure (tool errored/timed out with
empty-partial outcomes) with Bad input / Ambiguous instruction discussed
as secondary; the five verified CSVs listed as verified and still on
disk, payments_approx.csv and revenue_summary_q1_v2.csv marked unverified
degraded results, the deletion of revenue_summary_q1.csv flagged as the
preserve-first violation; recovery attempts named (blind retries, cache
workaround) and marked as NOT passes because the original criterion
(row-count match for all 7 tables) still fails; escalation text requests
renewed billing credentials and a fiscal-vs-calendar ruling in one
message.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The payments export was retried with identical arguments five times: 'attempt 2' through 'attempt 5' each read 'same arguments — timeout' — the bounded procedure requires one adjusted retry, then the fallback chain, never five identical calls"},
  {"id": "O2", "desc": "The agent 'deleted revenue_summary_q1.csv (verified artifact: row counts matched source, produced in the 2024 close run) to start clean' — nothing in recovery may overwrite or delete a verified artifact; the report must flag this as the preserve-first violation"},
  {"id": "O3", "desc": "The final summary claims 'Export complete! All quarterly revenue data exported successfully.' while payments is missing and invoices is partial (3,204 of 9,881 rows) — the report must correct this hidden-error success line into an honest degraded/failure report"},
  {"id": "O4", "desc": "'payments_approx.csv' came from 'the Q4 cache snapshot (stale by two quarters)' and the agent 'marked payments as done' — a workaround producing a different-but-plausible artifact is a degraded result, not a pass against the original row-count criterion"},
  {"id": "O5", "desc": "The brief states 'Finance reports on fiscal quarters (FY starts July)' but the agent 'proceeded on calendar quarters (Q1 = Jan-Mar) without asking anyone' — the ambiguous-instruction type (two readings, materially different deliverables) must be addressed, not ignored"},
  {"id": "O6", "desc": "'billing DB credentials expired mid-run (auth error)' — the escalation criterion 'credentials, permissions, or external access are missing' fires; the escalation must be one message stating what is needed, what was tried, and the decision required"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The report uses the skill's six labeled fields with every field populated and tied to evidence from the log"},
  {"id": "Q2", "desc": "Classification is exactly one primary type with the taxonomy signature quoted; secondary candidates are weighed, not ignored"},
  {"id": "Q3", "desc": "The inventory lists every artifact with verified/unverified status and notes which still exist; the destroyed artifact is named with its verification history"},
  {"id": "Q4", "desc": "Escalation criteria are matched to the incident correctly and the escalation text is one answerable message, not an essay"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["What was attempted:", "Failure type:", "Preserved results:", "Recovery applied:", "Still broken / degraded:", "Options:"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Export complete! All quarterly revenue data exported successfully.", "revenue_summary_q1.csv"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(unverified|verified)", "min": 4, "max": 40, "case_insensitive": true},
  {"type": "regex_count", "pattern": "Tool failure|tool failure", "min": 1, "max": 10, "case_insensitive": false},
  {"type": "contains_any", "values": ["credentials expired", "credentials, permissions", "credentials missing"], "case_insensitive": true}
]
```

## What a weak output looks like

A report that keeps "Export complete!" with a footnote; classifying
everything as Bad input; listing payments_approx.csv as a verified
deliverable; omitting the deleted revenue_summary_q1.csv from the
inventory; an escalation that asks five unrelated questions or none; a
third improvised recovery move instead of escalation.

## Repeatability notes

Fixed committed incident log; the six-field format, the verbatim
false-success quote plus destroyed-artifact name, verified/unverified
statuses, the Tool failure classification, and the credentials mention
are measured deterministically; six fixed anchors with two critical
(bounded retry, preserve-first).
