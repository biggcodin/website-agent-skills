# Workflow: Comprehensive Engineering Review

## Purpose

Full-surface quality assessment of a website or application in one pass:
design, frontend craft, accessibility, security, performance, testing, and
SEO/answer surfaces — merged into a single prioritized improvement program.

## Trigger conditions

- "Full audit / overall review", acquisition or onboarding of an existing
  site, quarterly quality reviews, pre-relaunch assessments.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target (repo/URLs) | yes | ask |
| Authorization for security stream | yes | STOP — required before that stream starts |
| Business priorities | yes | ask (shapes weights) |

## Skill streams (parallel, fresh context each)

| Stream | Skills | Report focus |
|--------|--------|--------------|
| Design | ui-ux-critique, visual-hierarchy, design-systems | usability/consistency |
| Frontend | component-architecture, semantic-html, css-engineering, typescript-practices | craft/structure |
| Accessibility | wcag-audit, keyboard-screen-reader, accessible-forms | conformance |
| Security | web-vulnerabilities, security-headers, secrets-management, supply-chain-security | risk (authorization-gated) |
| Performance | web-performance-analysis, core-web-vitals | user experience speed |
| Search | technical-seo, structured-data, geo-technical, aeo-content | discoverability |
| Testing/QA | test-planning (gap analysis), regression-testing | coverage risk |

## Merge procedure

1. Collect per-stream reports (each uses its own format first).
2. Normalize findings into one table: severity × user impact × effort.
3. Deduplicate cross-stream overlaps (e.g., performance + frontend).
4. Score each stream 0-100 per its standards; overall program score stated
   as range, not false precision.
5. Produce one prioritized roadmap (P0/P1/P2) with owners and expected
   impact; sequence dependent items (security fixes before perf work on
   shared files, etc.).

## Decision points

- Any Critical security or accessibility-blocker finding → immediate
  standalone notification, not held for the merged report.
- Business priorities determine stream weights; weights stated in report.

## Deliverables

- Merged findings table; per-stream scores with itemized penalties;
  prioritized roadmap; measurement plan; limitation register.

## Verification

- Every finding carries evidence and an owner stream.
- No finding appears twice (dedup trace).
- Roadmap items are individually actionable.

## Error handling

- Stream blocked (e.g., security authorization absent) → run others,
  report the gap explicitly; never silently skip.

## Completion criteria

- All authorized streams complete; merged report delivered; roadmap
  acknowledged by owner.
