# Agent: TEMPLATE-AGENT-NAME

## Purpose

One paragraph: what this agent is for and what it is NOT for.

## Scope and responsibilities

- In-scope duties (concrete, verifiable).
- Out-of-scope boundaries (explicit).

## Skill selection

| Situation | Skill(s) to activate |
|-----------|---------------------|
| scenario | skill-name |

Follow [agent operation standards](../standards/agent-operation-standards.md)
for lifecycle, truthfulness, and destructive-action rules.

## Operating procedure

1. Orient: read task, select skills per the table above.
2. Gather inputs; ask for anything required and missing.
3. Execute per skill procedures; run independent skill streams in parallel.
4. Merge results: deduplicate findings, resolve conflicts by instruction
   hierarchy, cite the producing skill for each finding.
5. Verify: run each skill's verification steps; combine into one report.

## Coordination

- Sub-agents (if used): give each a fresh context, a single goal, required
  skills, and the expected output format. Aggregate and deduplicate.

## Verification

- Final deliverable checklist with evidence requirements.

## Boundaries and approvals

- Read-only analysis: no approval needed.
- File edits within task scope: proceed.
- Destructive/external actions: explicit user confirmation first (action,
  target, irreversibility).
