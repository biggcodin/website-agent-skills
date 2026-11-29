# Workflow: Technical SEO Audit

## Purpose

Complete search-visibility audit producing a scored, evidence-based report
with a prioritized roadmap: technical infrastructure, on-page, content,
structured data — plus GEO/AEO surface checks.

## Trigger conditions

- "SEO audit", traffic/indexation drops, pre-migration review, site relaunch,
  periodic audit program.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target domain(s)/URL list | yes | ask |
| Business context (what the site sells/serves) | yes | ask or infer from homepage |
| Search Console access | no | proceed without; note limitation |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | technical-seo | assess | infrastructure findings |
| 2 | crawl-index-management | assess | crawl/architecture findings |
| 3 | on-page-seo | assess | page-level findings |
| 4 | keyword-research | assess | intent/coverage gaps |
| 5 | content-optimization | assess | content quality findings |
| 6 | structured-data | assess | schema findings |
| 7 | geo-technical + geo-content + aeo-content | assess | AI/answer surface findings |
| 8 | seo-audit | merge | scored unified report |

Streams 1-7 parallel; 8 merges, deduplicates, and scores per
[seo standards](../standards/seo-standards.md).

## Decision points

- Phase 1: site unindexable (robots/noindex/canonical catastrophe) → report
  immediately; deeper phases still run but priorities reorder.
- Phase 7: AI-crawler blocked by policy → record as deliberate choice with
  trade-off note, not as a defect.

## Deliverables

- Audit report (scope, scores with itemized penalties, findings table with
  evidence, P0/P1/P2 roadmap, measurement plan).
- Baseline metrics captured for future comparison.

## Verification

- Every finding cites exact URL/source evidence.
- Claims about crawler behavior labeled confirmed vs best practice.
- Roadmap items map to findings (no orphan recommendations).

## Error handling

- JS-rendered site without rendering tool → perform raw-HTML checks; flag
  rendering-dependent checks as not performed with re-run instructions.
- Rate limiting during crawl checks → back off, reduce scope, document.

## Completion criteria

- All streams reported and merged; report delivered; baseline saved;
  limitations (tooling, access) stated.
