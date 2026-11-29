# Workflow: Code Review and Refactoring

## Purpose

Review-driven quality improvement: evidence-based code review, severity-
triaged findings, safe refactoring execution, and verified behavior
preservation.

## Trigger conditions

- PR review requests, "improve/clean up this code", quality sprints, tech
  debt paydown programs.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Code under review (diff/branch/files) | yes | ask |
| Change intent (bugfix/feature/refactor) | yes | infer from commits, confirm |
| Repo standards docs | no | fall back to shared standards |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | code-review | review | severity-tagged findings |
| 2 | technical-debt | review | debt classification (if broader scope) |
| 3 | triage + plan | decide | ordered remediation plan |
| 4 | refactoring (with tests-first) | fix | refactored code |
| 5 | clean-code + design-patterns | fix | targeted improvements |
| 6 | unit-integration-testing | verify | behavior preservation evidence |
| 7 | code-review (re-verify) | verify | closure verdict |

## Decision points

- Findings are Blocker/security class → fix before any cosmetic refactor.
- No characterization tests exist for refactor targets → write them first
  (refactoring skill rule); skip refactor if tests cannot pin behavior.
- Review verdict `approve` with only Nits → do not refactor; note optional
  follow-ups.

## Deliverables

- Review report (per [code review standards](../standards/code-review-standards.md));
  refactoring diff with mechanics documented; test evidence; updated debt
  register if in scope.

## Verification

- Behavior preservation: test suite passes before/after; characterization
  tests written where missing.
- Each refactor motivated by a named finding — no unmotivated churn.

## Error handling

- Tests cannot be made to pass post-refactor → revert refactor, report the
  behavior discrepancy found (that is a real bug discovery, not failure).
- Review disagreement with repo conventions → repo conventions win; note
  the discrepancy for standards discussion.

## Completion criteria

- Findings triaged (fixed/deferred-with-owner); refactors verified;
  report delivered.
