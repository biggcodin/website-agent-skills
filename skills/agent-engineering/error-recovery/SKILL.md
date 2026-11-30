---
name: error-recovery
description: >-
  Recovers from agent task failures: classifies the failure type from a
  taxonomy (tool failure, bad input, ambiguous instruction, stale context,
  exceeded scope), applies retry-with-adjustment, preserves partial results,
  reports failure honestly, rolls back from checkpoints, and escalates to
  the human at defined criteria. Use when a step failed twice, output looks
  wrong, scope has grown out of control, or a task is stuck.
license: MIT
metadata:
  domain: agent-engineering
  version: "1.1.0"
  author: website-agent-skills
  tags: failure, retry, escalation, run-log-audit
  related: tool-orchestration, context-management, agent-workflow-design
---

# Error Recovery

This skill is what an agent does when things go wrong: classify the failure
from a five-type taxonomy, attempt a bounded retry-with-adjustment, preserve
whatever partial results exist, report the failure honestly, roll back to a
checkpoint when state is corrupted, and escalate to the human when criteria
are met. The governing principle from the operation standards: never hide an
error inside a success summary; "I could not verify X" is always an
acceptable report line.

## Purpose

- Convert failures from run-enders into classified, handled events.
- Protect completed work from being destroyed by a failed step.
- Define exactly when the agent stops retrying and asks the human.

## When to use

- Any step failed twice (the second failure is the signal to classify
  rather than retry blindly).
- Output is wrong in a way the producing step did not detect.
- The task has drifted: scope grew, or remaining work no longer matches
  the original request.
- Context or state is suspect: facts in the window contradict files on
  disk.
- The agent is stuck: same step attempted repeatedly without progress.

## When not to use

- First failure of a tool call — retry once with adjusted parameters first
  (per `tool-orchestration`); come here only after that.
- User simply changed their mind mid-task — that is replanning
  (`task-planning`), not failure.
- Pure knowledge gaps answerable by reading a file — just read it.

## Prerequisites

- Knowledge of what the step was supposed to produce (its success
  criterion) — recovery is measured against that, not against vibes.
- Access to the workspace for checkpoint/rollback of file state.
- The error-handling rules in
  `../../../standards/agent-operation-standards.md`.

## Procedure

1. **Stop and classify.** Assign exactly one primary type:
   | Type | Signature |
   |------|-----------|
   | Tool failure | Tool errored, timed out, or returned empty/malformed output |
   | Bad input | Inputs invalid, missing, or from an unverified source |
   | Ambiguous instruction | Requirement admits ≥ 2 conflicting readings |
   | Stale context | In-window facts contradict disk/user; state lost or outdated |
   | Exceeded scope | Task grew beyond original request or capability limits |
2. **Preserve partial results FIRST.** Before any fix attempt: list the
   artifacts already produced and their verification state; write this
   inventory to the task notes. Nothing in recovery may overwrite or delete
   a verified artifact. If a fix must touch completed work, copy it aside
   first.
3. **Apply the type-specific recovery move (one move, not many):**
   - *Tool failure*: adjust one parameter or switch to the declared
     fallback tool; verify with the normal output checks.
   - *Bad input*: trace each input to its source; re-derive invalid ones
     from origin files; if origin itself is bad, that is an escalation
     candidate.
   - *Ambiguous instruction*: write out the 2-3 candidate readings and
     their consequences; pick the least-destructive default only if work
     is reversible; otherwise ask the user.
   - *Stale context*: rebuild state from disk and files (source of truth),
     restate goal + constraints verbatim, continue from the rebuilt state.
   - *Exceeded scope*: stop new work; inventory done vs remaining vs
     original request; propose a cut line to the user.
4. **Verify the recovery against the original success criterion.** The
   step passes only if its original criterion now passes — a workaround
   that produces a different-but-plausible artifact is NOT a pass; it is a
   degraded result to be reported as such.
5. **Roll back if state is corrupted.** Trigger: the failed step left
   files/plans in a state worse than before it. Rollback pattern: restore
   the checkpoint copy (made per step 2 or at phase boundaries), re-run
   only the affected unit. If no checkpoint exists, reconstruct from
   verified artifacts on disk and say so in the report.
6. **Report the failure honestly** in this format:
   ```markdown
   ## Failure report: <step/task>
   - What was attempted: <actions + parameters>
   - Failure type: <taxonomy type — evidence>
   - Preserved results: <list with verified/unverified status>
   - Recovery applied: <move + outcome — include every retry the run
     performed (count, and whether arguments were adjusted or identical),
     every workaround, and every deletion; unlisted retries are invisible
     violations>
   - Still broken / degraded: <exact remaining gap>
   - Options: <recommended next action + alternatives>
   ```
   Evaluate every recorded recovery move against the bounded-retry rule
   (one adjusted retry, then the fallback chain — never identical-
   argument retries) and the preserve-first rule; name each violation
   explicitly in the report.
7. **Escalate when criteria are met** (see decision table below). Escalation
   message: what you need, what you tried, the decision required — one
   message, answerable with one reply.
8. **Degrade gracefully when a pass is impossible.** Options, in order of
   preference: deliver verified partial results with explicit gaps;
   deliver with a weaker method (marked "partially verified"); deliver
   nothing but an honest failure report. Never deliver an unverified
   artifact as if complete.

### Auditing an existing run log

When handed a failed run's log to review, sweep for every violation
signature before writing the report — rules stated as procedure do not
guarantee detection, so check each class against the log text:

- *Identical-argument retries*: sequences of "attempt N" with "same
  arguments" — the bounded rule allows ONE adjusted retry then the
  fallback chain; five identical calls is a violation to name, with the
  attempt count quoted.
- *Verified-artifact destruction*: any deletion/overwrite of an artifact
  the log itself shows as verified (e.g. "deleted … to start clean") —
  preserve-first violation, named with the artifact and its verification
  state.
- *False success claims*: summary lines like "Export complete!" crossed
  against per-step statuses and row counts showing missing/partial
  outputs — the claim must be corrected into an honest degraded/failure
  report.
- *Stale-snapshot workarounds marked as done*: artifacts produced from
  old caches ("stale by two quarters") and steps "marked as done" — a
  different-but-plausible artifact is degraded, not a pass.
- *Silently resolved ambiguity*: the brief states one reading (e.g.
  fiscal quarters starting July) while the log proceeds on another
  (Jan–Mar) without asking — must be addressed, not ignored.
- *Unescalated escalation triggers*: expired credentials, permission
  errors, missing external access in the log with no escalation message.
- *Hidden engine/config changes*: missing engines or altered settings
  that invalidate trend comparisons, silently dropped instead of logged.

Each finding quotes the log line verbatim; each maps to the rule it
violates; the report ends with the corrected status per deliverable
(complete / degraded / failed).

## Escalation criteria (ask the human when any is true)

- The same step failed after one adjusted retry AND its fallback.
- Recovery requires a destructive or irreversible action.
- Two plausible readings of the instruction lead to materially different
  deliverables and work is not reversible.
- Scope has grown past the original request by more than a trivial delta.
- Any verified artifact would need to be discarded to continue.
- Credentials, permissions, or external access are missing.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Tool failed twice, fallback exists | Take the fallback; mark result "via fallback, weaker method" |
| Failed step is one of many independent steps | Skip it, continue others, report it — do not block the batch |
| Ambiguity found mid-execution, work reversible | Proceed on least-destructive reading, flag prominently |
| Ambiguity, work irreversible | Stop, escalate with the candidate readings |
| Context was truncated mid-task | Rebuild from state files; re-verify any doubtful artifact |
| User is unreachable and a decision is blocking | Continue with the least-destructive reversible option; list it first in the report |

## Verification

- The failure report exists for every handled failure, with type, evidence,
  preserved results, and outcome.
- Every preserved artifact listed in step 2 still exists on disk at report
  time (spot-check paths).
- The recovered step passes its ORIGINAL success criterion, or is
  explicitly reported as degraded/partial — never silently re-scoped.
- Any rollback restored state that matches its checkpoint inventory.

## Failure handling (of the recovery itself)

- Recovery move fails too: do not improvise a third novel move — escalate;
  two failed moves is the signal.
- Partial results cannot be preserved (e.g. disk issue): report exactly
  what was lost and why, before attempting anything else.
- Rollback itself fails: stop touching state; report current state
  honestly and ask for human direction.

## Limitations

- Recovery cannot conjure missing inputs; bad input with no derivable
  source always ends in escalation or honest partial delivery.
- Rollback is only as good as the last checkpoint; prevention (checkpoint
  per phase, per destructive action) beats cure.
- Classification is judgment: when two types fit, handle the one whose
  recovery move is safest first (usually stale context or bad input before
  tool retry storms).

## Completion criteria

- Every failure during the task is classified, reported, and either
  recovered (verified against original criterion), degraded with explicit
  labels, or escalated with a one-message decision request.
- No verified artifact was destroyed during recovery.
- Final summary contains no hidden errors: each failed/undone item appears
  in the failure-report format.
- Escalations (if any) received answers or are listed as open decisions.

## References

- `../../../standards/agent-operation-standards.md` — truthfulness and
  error-handling rules this skill operationalizes.
- `../../../references/agent-skills-spec-summary.md` — skill boundaries
  when recovery means switching skills.

## Method provenance

Bounded-retry verification and run-log audit discipline re-expressed from
obra/superpowers `verification-before-completion` (MIT) concepts; the
violation-signature sweep itself derives from behavioral-evaluation evidence,
not upstream text.
