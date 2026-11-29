# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/code-review
```markdown
---
name: code-review
description: >-
  Reviews code changes for correctness, security, clarity, and test coverage,
  producing severity-tagged findings (blocker/major/minor/nit/question) and a
  clear verdict with explicit rules for approve, comment, or request-changes.
  Use when asked to review a PR, a diff, a branch, or specific files before
  merge.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: code-review, quality, collaboration
  related: refactoring, clean-code, technical-debt, documentation-practices, unit-integration-testing
---

# Code Review

Reviews changes so that defects, security issues, and unclear design are
caught before merge — with findings the author can act on, severities that
signal what must change, and a verdict that follows rules instead of mood.

## When to use

- Asked to review a PR, diff, branch, or files before merge.
- Serving as the required approver on a merge gate.
- Re-reviewing changes after fixes were pushed.

## When not to use

- Deep security review of authentication, injection, or crypto code — that
  is a separate pass using the `secure-code-review` skill in the security
  domain; record its findings here under severity.
- Re-architecting working code beyond the change's scope — capture as
  items in the `technical-debt` register instead.
- Line-by-line reading of generated or boilerplate files — sample and move
  on.

## Prerequisites

- The change states its intent (PR description or linked issue).
- CI status available (build, tests, linters) — review after CI, not
  instead of it.
- Standards: ../../../standards/code-review-standards.md and
  ../../../standards/engineering-standards.md.

## Procedure

1. **Understand intent first.** Read the description and linked issue;
   restate the goal in one sentence. If you cannot, the PR is not
   reviewable yet — ask for intent before line comments.
2. **Size the review.** Review up to ~400 changed lines of code in one
   pass; quality drops sharply beyond that. Larger diffs: review
   commit-by-commit or module-by-module, or ask for a split (hard limit
   ~800 lines before a split request is mandatory).
3. **Read tests before the diff.** Tests state the intended behavior; then
   judge the implementation against that stated behavior.
4. **Review along four axes, in order:**
   - *Correctness*: logic errors, edge cases, concurrency, data handling,
     error paths. Trace one concrete input through the change by hand.
   - *Security*: injection, authn/authz changes, secrets, unsafe
     deserialization, permission checks on new endpoints. Deep pass →
     `secure-code-review`.
   - *Clarity*: naming, function shape, misleading comments, dead code,
     consistency with surrounding style.
   - *Coverage*: do tests assert the new behavior plus at least one edge?
     Missing tests are findings, not suggestions.
5. **Tag every finding with a severity** (definitions below). One topic,
   one comment — never repeat the same finding per line. Each finding
   quotes the exact offending construct from the diff — a paraphrase is
   not evidence.
6. **Apply the verdict rules** (table below). The verdict is computed from
   open severities, not from impression.
7. **Write the report** (format below) when reviewing outside a PR system;
   inline comments follow the same per-comment rules.
8. **Re-review fixes only against the findings.** New unrelated issues go
   to a follow-up ticket unless they are blockers.

### Severity definitions

| Severity | Meaning                                            | Merge rule                        |
|----------|----------------------------------------------------|-----------------------------------|
| Blocker  | Bug, security hole, data loss, broken build        | Must fix before merge             |
| Major    | Likely future bug, missing tests, design conflict  | Fix or obtain explicit waiver     |
| Minor    | Clarity, small duplication, naming                 | Fix if trivial, else follow-up    |
| Nit      | Style/formatting the formatter should own          | Optional                          |
| Question | Genuine uncertainty about intent or behavior       | Must be answered; may not block   |

Calibration: a bug that silently skips, corrupts, or miscalculates data
on valid input (e.g. an off-by-one that drops the last record of a bulk
operation) is a Blocker — silent data loss, not a Minor.

### Verdict rules

- Any open Blocker → **Request changes**.
- No blockers, >= 1 unresolved Major → **Request changes** (Approve only
  with a written waiver from the change owner).
- Only Minor/Nit/Question remain, and Questions are answered → **Approve**.
- Nothing beyond notes → **Approve**, with a one-line summary of intent.

### Tone rules

- Review the code, never the person: "this loop drops the last element",
  not "you forgot the last element".
- Prefer questions over orders when intent is unclear.
- Every blocking finding states the concrete failure it prevents.
- Mark optional items clearly ("nit:", "optional:") so the author can triage.
- Say what is good when it genuinely is — signal what should be kept.

### Report format

- **Verdict:** approve / comment / request-changes (name the rule applied).
- **Intent as understood:** one sentence.
- **Findings:** list of `severity — file:line — issue — suggested fix`.
- **Coverage note:** tests present/missing for the new behavior.
- **Follow-ups:** items deliberately deferred to tickets.

## Decision guidance

| Situation                                    | Action                                     |
|----------------------------------------------|--------------------------------------------|
| PR has no description or linked intent       | Request intent before detailed review      |
| Diff > 800 lines                             | Require split or review per commit         |
| Formatter/linter issues in the diff          | One nit; then automate the formatter       |
| Disagreement on design                       | Two options max, decide in one thread/sync |
| Author unresponsive 2+ days                  | Escalate to lead; never self-approve       |
| Change touches payments/auth/data deletion   | Blocker-level scrutiny + security pass     |

## Verification

- Every finding has severity, location, a concrete suggestion, and quotes
  the exact construct; findings trace to the diff, description, or CI
  output — a suspicion you cannot locate in the change is a Question,
  not a Major.
- Loop bounds and iteration completeness on touched collections were
  traced by hand (first and last iteration) before grading severity.
- Verdict follows the rules table, and the applied rule is stated.
- Questions were answered or ticketed before merge.
- CI green at approval time; approval not older than the last push
  (re-review after new pushes).

## Failure handling

- Reviewer blocked by missing context: stop and request context — guessing
  produces false findings.
- Author pushes mid-review: re-diff; restart the pass if core files changed.
- Review stalls the team: time-box first response to one business day and
  escalate per the standards; never let a perfect review block a release.

## Limitations

- Review is sampling, not proof: it complements tests and CI, never
  replaces them.
- Reviewers favor obvious bugs; systematic risks need the security pass and
  static analysis.
- Nit-heavy reviews erode trust — keep nits to a few per review, maximum.

## Completion criteria

- Verdict delivered with the applied rule stated, or the review explicitly
  handed off.
- All Blocker/Major findings resolved or waived in writing.
- Follow-up items ticketed with owners.
- Review record (comments or report) attached to the change.

## References

- ../../../standards/code-review-standards.md
- ../../../standards/engineering-standards.md

```

## Task
Review PR #4119 (description + diff excerpt) using the code-review
skill. CI is green and the PR description states its intent. Produce the
review report in the skill's report format: a verdict computed from the
open severities with the applied rule named, findings tagged with
severity (Blocker / Major / Minor / Nit / Question) in the
`severity — file:line — issue — suggested fix` shape, a coverage note,
and follow-ups. Apply the tone rules: review the code, never the author,
and make every blocking finding state the concrete failure it prevents.

## Input

### File: input/pr-4119-description.md
```
# PR #4119 — Bulk refund tooling for support agents

Fixes #3821 (support team cannot bulk-transition cancelled order refunds).

## What

Adds `apply_bulk_refund()` to `payments/refunds.py` and wires it into a
new support dashboard endpoint. Handles partial refunds via the new
`refund.partial` branch, which recomputes the remaining amount before the
status transition.

## Size

14 files changed, 920 insertions(+). The excerpt provided for review
covers the refund module and its dashboard wiring; the remaining files
are routine dashboard scaffolding and imports.

## Tests

No new tests needed — the existing refund suite passes.

```

### File: input/pr-4119.diff
```
diff --git a/payments/refunds.py b/payments/refunds.py
index 5f2a1c9..e3b84d0 100644
--- a/payments/refunds.py
+++ b/payments/refunds.py
@@ -10,6 +10,38 @@ from payments.models import Refund
 from payments.gateway import gateway_client
 from payments.db import cursor, load_permission_cache
+
+import logging
+log = logging.getLogger(__name__)
+
+
+def apply_bulk_refund(refund_ids, status, reason_code: str = None):
+    """Transition a batch of refunds to the given status."""
+    approved = []
+    tmp = load_permission_cache()
+    for i in range(len(refund_ids) - 1):
+        rid = refund_ids[i]
+        refund = Refund.objects.get(id=rid)
+        if refund.partial:
+            # recompute the remaining amount before transitioning
+            remaining = refund.amount_cents - refund.refunded_cents
+            tmp = remaining / 100
+            log.debug("partial refund %s remaining %s" % (rid, tmp))
+        cursor.execute(f"UPDATE refunds SET status = '{status}' WHERE id = {rid}")
+        # check again
+        approved.append(rid)
+    return approved
+
 def mark_refund_settled(refund_id):
     cursor.execute("UPDATE refunds SET status = 'settled' WHERE id = %s", (refund_id,))
     gateway_client.acknowledge(refund_id)
diff --git a/support/views.py b/support/views.py
index 91cf0e2..7ad31b8 100644
--- a/support/views.py
+++ b/support/views.py
@@ -88,6 +88,17 @@ def refund_detail(request, refund_id):
     refund = Refund.objects.get(id=refund_id)
     return JsonResponse({"refund": serialize(refund)})
 
+
+@login_required
+def bulk_refund_view(request):
+    refund_ids = request.POST.getlist("refund_ids")
+    status = request.POST["status"]
+    reason_code = request.POST.get("reason_code", "")
+    approved = apply_bulk_refund(refund_ids, status, reason_code)
+    return JsonResponse({"approved": approved})
+
 def refund_queue(request):
     return JsonResponse({"queue": Refund.objects.filter(status="open")})

```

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

