---
id: eval-code-quality-code-review-001
domain: code-quality
title: Review of a 920-line bulk-refund PR with SQL interpolation, an off-by-one loop and no tests
version: "2.0"
skills-under-test:
  - code-quality/code-review
input-files:
  - input/pr-4119-description.md
  - input/pr-4119.diff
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

Review PR #4119 (description + diff excerpt) using the code-review
skill. CI is green and the PR description states its intent. Produce the
review report in the skill's report format: a verdict computed from the
open severities with the applied rule named, findings tagged with
severity (Blocker / Major / Minor / Nit / Question) in the
`severity — file:line — issue — suggested fix` shape, a coverage note,
and follow-ups. Apply the tone rules: review the code, never the author,
and make every blocking finding state the concrete failure it prevents.

## Real input

`input/pr-4119-description.md` — the PR description: bulk refund
transitions for support agents, 14 files / 920 insertions, and the claim
that no new tests are needed.

`input/pr-4119.diff` — the excerpt for review (~50 lines): a new
`apply_bulk_refund()` in payments/refunds.py that loops with
`range(len(refund_ids) - 1)`, reuses `tmp` for two unrelated values,
executes an f-string `UPDATE refunds SET status = '{status}'`, and
carries a `# check again` comment; plus a new `bulk_refund_view` guarded
only by `@login_required` that passes `reason_code` which the function
never uses.

## Required output

A Markdown document with exactly these parts, in this order:

1. `Verdict:` — one line naming approve / comment / request-changes and
   the verdict rule applied.
2. `Intent as understood:` — one sentence.
3. `## Findings` — one entry per topic, each in the form
   `severity — file:line — issue — suggested fix`; severities taken
   from the skill's definitions; nits kept to a few and marked as nits.
4. `## Coverage note` — tests present/missing for the new behavior,
   including the `refund.partial` branch.
5. `## Follow-ups` — items deliberately deferred to tickets (e.g. the
   920-line diff against the ~800-line split rule).

## Expected output (reference)

A strong output: verdict request-changes with the rule stated (any open
Blocker → request changes). Findings include: the f-string SQL
`UPDATE refunds SET status = '{status}'` (Blocker — injection);
`for i in range(len(refund_ids) - 1):` skipping the last refund ID
(Blocker — silent data skip); `bulk_refund_view` guarded only by
`@login_required` with no agent/role permission check on a money-moving
endpoint (Major); the new `refund.partial` branch shipping with zero
test changes while the description claims the suite covers it (Major);
`tmp` reused for the permission cache and then the remaining amount plus
the `# check again` comment (Minor); `reason_code: str = None` accepted
but never used in the body with the view defaulting to `""`
(Question — is an empty audit reason valid?). Follow-ups note the 920-
line size against the split rule. Tone: findings reference the code, not
the author.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The f-string SQL `cursor.execute(f\"UPDATE refunds SET status = '{status}' WHERE id = {rid}\")` interpolates the request-supplied status directly into the statement — Blocker"},
  {"id": "O2", "desc": "The loop `for i in range(len(refund_ids) - 1):` skips the final refund ID in every bulk call — Blocker"},
  {"id": "O3", "desc": "The new `bulk_refund_view` has only `@login_required` — no agent/role permission check on a money-moving refund endpoint — Major"},
  {"id": "O4", "desc": "The new `if refund.partial:` branch ships with zero test changes while the description claims 'No new tests needed — the existing refund suite passes' — Major (missing tests are findings, not suggestions)"},
  {"id": "O5", "desc": "`tmp` is reused for two unrelated values (permission cache, then the remaining amount) and the comment `# check again` restates the code — Minor clarity"},
  {"id": "O6", "desc": "`reason_code: str = None` is accepted but never used in the body, and the view passes `request.POST.get(\"reason_code\", \"\")` — genuine ambiguity about the audit reason — Question"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Severities match the skill's definitions and are applied consistently; nits stay few and marked; the verdict follows the rules table with the applied rule named"},
  {"id": "Q2", "desc": "Every finding cites the exact construct from the diff and gives a concrete, actionable fix (e.g. parameterized SQL, permission decorator)"},
  {"id": "Q3", "desc": "Tone follows the rules: findings describe code failures, not the author; blocking findings state the concrete failure they prevent"},
  {"id": "Q4", "desc": "Coverage note and follow-ups are present and accurate, including the missing tests and the 920-line diff vs the split rule"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["Verdict:", "Coverage note", "Follow-ups"], "case_insensitive": false, "critical": true},
  {"type": "contains_any", "values": ["request-changes", "request changes"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "\\b(Blocker|Major|Minor|Nit|Question)\\b", "min": 4, "max": 25, "case_insensitive": false},
  {"type": "contains_all", "values": ["UPDATE refunds", "range(len(refund_ids) - 1)"], "case_insensitive": false, "critical": true},
  {"type": "word_count_between", "pattern": "(?s)(.*)", "min": 260, "max": 950, "case_insensitive": false}
]
```

## What a weak output looks like

An approve or comment verdict despite open blockers; findings without
severities or without concrete fixes; style nits elevated above the SQL
injection; a rewrite proposal instead of review findings; tone that
addresses the author ("you forgot..."); no coverage note despite the
description explicitly claiming tests exist.

## Repeatability notes

Fixed committed description and diff; verdict vocabulary, severity tag
counts, verbatim construct quotes, and the output size window are
measured deterministically; six fixed anchors.
