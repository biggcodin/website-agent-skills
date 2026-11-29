# Workflow: TEMPLATE-WORKFLOW-NAME

## Purpose

One paragraph: the outcome this workflow produces and why it needs
coordinated skills rather than one skill.

## Trigger conditions

- When to invoke this workflow (task types, explicit requests).

## Required inputs

- | Input | Required? | Source if missing |

## Skill sequence

| # | Skill | Phase | Consumes | Produces |
|---|-------|-------|----------|----------|
| 1 | skill-name | phase | input | artifact |

Run independent phases in parallel; sequence only true dependencies.

## Decision points

- **After phase N:** if <condition> → route to <phase/skill>, skip <phase>,
  or stop with report.

## Deliverables

- Artifact list with locations and formats.

## Verification

- Cross-phase checks (e.g., every security finding has a remediation owner).

## Error handling

- Missing input → ask, do not guess.
- Phase failure → record partial results, continue independent phases,
  report gaps honestly.

## Completion criteria

- Checklist defining workflow "done" and the final report contents.
