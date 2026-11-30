# Workflow: Security Assessment and Remediation

## Purpose

Authorized end-to-end security review: scope confirmation, parallel
assessment streams, severity-rated findings, prioritized remediation, and
verified retests.

## Trigger conditions

- "Security review/audit", pre-launch gates, post-incident re-assessment,
  major dependency or auth changes.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Authorization (ownership/written permission) | yes | STOP — ask, do not proceed |
| Target inventory (repos, URLs, services) | yes | ask |
| Known constraints (no-prod probing windows) | no | assume passive-only |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | threat-modeling | orient | trust boundaries, threat register |
| 2 | web-vulnerabilities + security-headers | assess | web findings |
| 3 | api-security + authn-authz | assess | API/auth findings |
| 4 | secrets-management + supply-chain-security | assess | repo/chain findings |
| 5 | secure-code-review | assess | code findings (targets streams 2-4 hotspots) |
| 6 | vulnerability-assessment | triage | scored, deduplicated register |
| 7 | remediation handoff | fix | assigned fixes |
| 8 | vulnerability-assessment (retest) | verify | closure evidence |

Streams 2-5 run in parallel with fresh context each; 1 feeds all; 6 merges.

## Decision points

- Phase 1: critical design flaw found → report immediately (do not wait for
  full assessment).
- Phase 6: any Critical finding → notify owner before completing the report.
- Suspected active compromise at any point → stop, escalate to human owner.

## Remediation classification gates

Every proposed fix is classified into the most restrictive category that
applies (adapted from the fixer policy in groundfeel/securityskills, MIT):

| Class | Meaning | Gate |
|-------|---------|------|
| auto-fix | Mechanical, provably behavior-preserving | May apply; verify with the named tests |
| assisted-fix | Small patch needing human judgment | Apply only with owner review of the diff |
| guidance-only | Advice, no patch emitted | Owner implements |
| human-review-required | Never auto-applied | Owner action mandatory |

Human-review is mandatory (never auto-fix) when the fix touches: secret
rotation or any credential handling; authentication, authorization, session,
or crypto logic; payment or money-moving paths; destructive operations
(deletes, migrations, data purges); changes that weaken a control to make a
tool pass; schema or permission-model changes; anything whose failure mode
is silent data corruption. Every emitted fix carries a test strategy: the
named tests that prove the fix works and did not change legitimate behavior,
plus rollback guidance.

## Deliverables

- Security report per [security standards](../standards/security-standards.md):
  findings table (severity/evidence/fix/confidence), scope covered and not
  covered, limitations, next actions.
- Remediation verification table (retest evidence per fixed finding).

## Verification

- Every finding independently verifiable from its evidence column.
- Retest evidence for every remediated finding.
- No exploit execution, data extraction, or service degradation during the
  assessment (passive-first evidence rules held).

## Error handling

- Authorization ambiguous → pause the whole workflow and ask.
- Tool/scanner failure → fall back to manual checklist procedures per skill;
  record which checks were manual.

## Completion criteria

- Report delivered; Critical/High findings have owners and dates; retests
  complete or explicitly pending; limitations stated.
