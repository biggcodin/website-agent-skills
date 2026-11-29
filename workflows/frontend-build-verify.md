# Workflow: Frontend Build and Verify

## Purpose

Implement a frontend feature or fix with quality gates: architecture fit,
semantic markup, typed boundaries, tests, accessibility floor, and
self-review — so handoff quality is verifiable, not aspirational.

## Trigger conditions

- New frontend feature/bugfix task; "build X", "fix Y" on web UI work.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Task description with acceptance criteria | yes | ask |
| Repo access + local run instructions | yes | ask |
| Design reference | no | build to semantic/accessible baseline |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | task-planning | orient | step plan with verification points |
| 2 | frontend-architecture | orient | placement/rendering decision |
| 3 | component-architecture + semantic-html | implement | markup and component structure |
| 4 | css-engineering + typescript-practices | implement | styling and typed logic |
| 5 | state-management | implement | state wiring (only if shared state) |
| 6 | frontend-testing | verify | unit/integration/E2E coverage |
| 7 | keyboard-screen-reader + accessible-forms | verify | a11y floor evidence |
| 8 | frontend-debugging | verify | any issue triaged and resolved |
| 9 | code-review (self) | verify | verdict on own diff |

## Decision points

- Step 2: if the change crosses module boundaries, record an ADR-style note.
- Step 8: if root cause is architectural, stop patching; escalate scope.

## Deliverables

- Working change meeting acceptance criteria; test coverage; updated docs
  if behavior/contract changed; honest "what was not verified" list.

## Verification

- Lint/typecheck/tests pass in changed scope.
- Manual or E2E evidence for the acceptance criteria.
- Keyboard + contrast floor checked for new interactive UI.

## Error handling

- Blocked by missing backend/API: implement against a mocked contract,
  document the assumption, flag integration risk.
- Existing tests broken by intended behavior change: update tests and
  justify in the report; never delete tests to make suites pass.

## Completion criteria

- Acceptance criteria demonstrably met; gates green; diff self-reviewed;
  no debug artifacts; report delivered.
