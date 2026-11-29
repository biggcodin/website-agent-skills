# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:53:01Z_

---

# Workflow: Quarterly Content Refresh Pipeline
Outcome: The workflow succeeds when the refreshed documentation is published to production, verified by automated checks for broken links and validation against the style guide.

## Phases
| # | Phase | Goal | Agent-skills | Emits (contract) |
|---|-------|------|--------------|------------------|
| 1 | Research | Identify outdated content sections across documentation corpus | research-skill | findings.json: {doc_id: string, section: string, issue: string, confidence: number, evidence: string[], timestamp: string}, PASS check: schema validation and confidence > 0.5 |
| 2 | Aggregation | Consolidate research findings, resolve duplicates and contradictions | aggregation-skill | consolidated_findings.json: {id: string, doc_id: string, section: string, issue: string, confidence: number, evidence: string[], sources: [string]}, PASS check: no duplicates, all entries have >0.5 confidence |
| 3 | Draft | Update outdated sections based on consolidated findings | writing-skill | updated_docs/: {doc_id: string, updated_sections: {section: string, old_content: string, new_content: string, change_summary: string}}, PASS check: all updated sections reference findings with >0.7 confidence |
| 4 | Review | Verify accuracy, style, and completeness of updates | review-skill | reviewed_docs/: {doc_id: string, status: "approved"|"rejected"|"needs_update", issues: string[], change_summary: string}, PASS check: no rejected docs with critical issues |
| 5 | Staging | Build and validate staging environment | build-skill | staging_build/: {build_id: string, validation_report: {broken_links: [], style_errors: []}}, PASS check: zero broken links and style errors |
| 6 | Publish | Deploy approved content to production | deployment-skill | production_deploy/: {deploy_id: string, deployment_log: string}, PASS check: all approved docs deployed with validation reports |

## Gates
| After phase | Condition | Decider | Branches |
|---|---|---|---|
| 2 | Confidence score < 0.6 for >20% of findings | Human | Reassign research / proceed with lower confidence |
| 3 | >30% of docs have rejected sections | Agent | Return to drafting / proceed with approved sections only |
| 5 | Any critical validation failures | Human | Fix issues / rollback to previous version |
| 6 | Before publishing | Human | Publish with current changes / delay publication |

## Fan-out (phase 1)
Units: Per-document research assignments; workers: 3 fresh contexts
Brief template:
Goal: Analyze assigned document(s) for outdated content
Input paths: input/docs/{doc_id}.md
Required skills: research-skill, fact-checking-skill
Output format: findings.json with schema defined in phase 1
Constraints: Document only findings with confidence >0.5, cite specific evidence, don't modify source files

## Aggregation (phase 2)
Validate: Check each worker's findings against the phase 1 schema; reject violations with specific clause
Dedup: For findings on same doc_id/section, keep highest confidence version, note "found by W1,W3"
Resolve: Contradadictions resolved by evidence strength, then by timestamp; unresolved go to gate
Cite: List all worker IDs that contributed to each finding in sources array
Contract rejection: Return to worker with violation statement; one rework round; if fails again, escalate to gate with both versions

## Human checkpoints
- Before phase 6 (publish): Present deployment summary with change impact analysis and rollback option. Irreversibility statement: "Publishing will make changes visible to all users; rollback would require manual intervention and may cause temporary inconsistency."

## Dry-run
1. Contract check: Research worker outputs findings.json with missing confidence field → rejected with "confidence field required per contract" → worker resubmits with confidence field → PASS.
2. Gate branch: Aggregation shows 25% findings with confidence <0.6 → human triggered gate → chooses to reassign research to specific problematic documents.
3. Aggregation disagreement: Worker 1 flags API documentation as outdated; Worker 3 says it's current → aggregator checks evidence strength → Worker 3 has more recent release notes → kept W3 finding with citation.
