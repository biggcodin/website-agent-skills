# Workflow: Accessibility Audit and Remediation

## Purpose

WCAG 2.2 AA conformance cycle: automated + manual audit, severity-rated
findings, remediation implementation, and verified retest.

## Trigger conditions

- "Accessibility audit", user-reported barriers, pre-release gates, legal
  review preparation, new component patterns.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target pages/components/flows | yes | ask |
| Environment (browser, AT available) | yes | state limits if absent |
| Prior audit results | no | run full audit |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | accessibility-testing | orient | audit plan, tooling check |
| 2 | wcag-audit | assess | automated scan results |
| 3 | accessible-html + keyboard-screen-reader | assess | manual findings |
| 4 | accessible-forms | assess | form findings |
| 5 | accessible-components | assess | widget findings |
| 6 | merge + classify | triage | SC-numbered severity report |
| 7 | remediation handoff | fix | code changes |
| 8 | accessibility-testing (re-run) | verify | closure evidence |

Streams 2-5 parallel; each follows
[accessibility standards](../standards/accessibility-standards.md).

## Decision points

- Blocker findings (cannot complete a core task with assistive tech) →
  report immediately to owner.
- Design-level root cause → route to ui-ux-design-reviewer instead of
  patching code.

## Deliverables

- Conformance report (findings table with SC numbers, severity, user
  impact, evidence, fixes), remediation verification table, list of checks
  not performable in the environment.

## Verification

- Automated scan clean of critical violations post-fix.
- Manual re-pass on each fixed flow (keyboard + screen reader where
  available).
- Honest AT-coverage statement (which tools were actually exercised).

## Error handling

- No screen reader available → document; run alternative verification
  (DOM inspection, focus order, name/role/value via devtools) and mark
  residual risk.
- Dynamic content complicating scans → test each state deliberately.

## Completion criteria

- Report delivered; blockers/criticals remediated and verified or explicitly
  scheduled; residual risks stated.
