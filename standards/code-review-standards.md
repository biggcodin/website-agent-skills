# Code Review Standards

Shared baseline for all review skills. Reviews are **consultative, evidence-
based, and prioritized** — never stylistic nitpicking.

## Review axes

1. **Correctness** — does it do what it claims, including edge and error
   cases?
2. **Security** — injection, authz gaps, secrets, unsafe deserialization
   (see [security standards](security-standards.md)).
3. **Clarity** — can a competent engineer maintain this without the author?
4. **Tests** — are behaviors pinned, including the regression path?
5. **Consistency** — does it follow the repo's documented standards?

Repo-documented standards always override personal preference. When no
standard exists, propose one instead of ad-hoc policing.

## Severity levels (tag every finding)

- **[Blocker]** must be fixed before merge — bugs, security holes, data loss.
- **[Major]** should be fixed — design problems, missing tests, perf traps.
- **[Minor]** worth doing — naming, small simplifications.
- **[Nit]** optional polish; zero obligation. Batch nits, never block on them.
- **[Question]** genuine uncertainty — needs an answer, not necessarily a
  change.

## Reviewer rules

- Read the description and tests **first**, then the diff.
- Review the changed lines and their blast radius (callers, contracts).
- Every finding cites file:line and, for non-obvious issues, the reason and a
  suggested fix.
- Distinguish fact ("this dereferences null when X") from preference
  ("I'd extract this"). Label accordingly.
- Assume competence and good intent in the author; write as a collaborator.
- Approve when blockers are resolved — do not re-litigate resolved threads.

## Author rules

- Small PRs (< ~400 changed lines) get materially better review.
- The description states what, why, how tested, and risk areas.
- Self-review the diff before requesting review.

## Report format

```
## Review summary
- Verdict: approve / request-changes / needs-discussion
- Coverage: what was reviewed (files, scope) and what was not

### Findings
| # | Severity | Location | Finding | Suggested action |

### Positive observations
### Questions for the author
```

## Non-goals

- Rewriting the author's approach without evidence of a defect.
- Blocking on formatting any formatter can handle.
- Silent approvals: "LGTM" without reading is a policy violation.
