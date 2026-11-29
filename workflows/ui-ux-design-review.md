# Workflow: UI/UX Design and Implementation Review

## Purpose

End-to-end design quality gate: reviews a designed or implemented interface
for usability, hierarchy, consistency, conversion, and accessibility, and
drives findings to verified fixes.

## Trigger conditions

- "Review this page/design", pre-launch checks, redesign verification,
  recurring quality audits.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target surface (URL/files/screenshots) | yes | ask |
| Primary user + job-to-be-done | yes | ask, or infer and state assumption |
| Design source (Figma export/design doc) | no | critique implementation directly |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | user-journey-mapping | orient | expected flow baseline |
| 2 | ui-ux-critique + visual-hierarchy | review | design findings |
| 3 | color-systems + typography-systems | review | consistency findings |
| 4 | landing-page-design or dashboard-design | review | domain-specific findings |
| 5 | responsive-design + interaction-design | review | responsive/interaction findings |
| 6 | accessibility skills (see a11y workflow) | review | conformance findings |
| 7 | ui-ux-critique (re-verify) | verify | closure evidence |

Phases 2-6 run in parallel (fresh context per stream); 1 before, 7 after.

## Decision points

- After phase 4: if the surface fundamentally mismatches user intent, stop
  critique and route to ux-research for re-discovery.
- Severity conflicts between design taste and a11y conformance: a11y wins.

## Deliverables

- Combined findings report (severity-tagged, location-cited, fix-attached)
  per [ui-ux standards](../standards/ui-ux-standards.md) report format.
- Priority-ordered remediation list.

## Verification

- Every finding: evidence + principle + fix.
- Re-verification pass after fixes: verdict reaches pass or pass-with-changes.

## Error handling

- No visual evidence available (code-only): state the limitation; review
  code semantics and structure only, flag visual checks as not performed.
- Missing user context: proceed with stated assumptions, clearly labeled.

## Completion criteria

- All parallel streams reported; findings deduplicated; fixes verified or
  explicitly deferred with owner and date.
