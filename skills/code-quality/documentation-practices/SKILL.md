---
name: documentation-practices
description: >-
  Decides what documentation code needs and keeps it accurate: README vs
  reference vs ADR choices, docstring standards for public APIs,
  example-driven docs with verified commands, a documentation review
  checklist, and a docs-as-code workflow. Use when writing docs, documenting
  an API, or fixing outdated documentation.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: documentation, readme, docstrings, docs-as-code
  related: code-review, clean-code, software-architecture, technical-debt, dependency-analysis
---

# Documentation Practices

Writes the documentation the code actually needs — no more, no less — and
keeps it true: the right doc type per question, docstrings that serve API
consumers, examples that run, and docs that live and version with the code.

## When to use

- Creating or updating a README, reference page, ADR, or docstrings.
- Asked to document an API, module, or workflow.
- Docs found stale or contradictory during review or onboarding.

## When not to use

- Explaining *why* a structural decision was made — that is an ADR; follow
  `software-architecture` for the decision record itself.
- Restating what code does line by line — use comments for "why" only
  (see `clean-code`).
- Internal scratch notes — do not commit them; link the ticket instead.

## Prerequisites

- Docs live in the repository (docs-as-code): markdown next to code or in
  a `/docs` tree, reviewed in PRs.
- Standards: ../../../standards/documentation-standards.md and
  ../../../standards/engineering-standards.md.

## Procedure

1. **Pick the doc type by the reader's question** (table below). One home
   per question; link, do not duplicate — duplicated docs diverge.
2. **Write the README first** for every deployable unit: what it is, when
   to use it, a quickstart that works, how to run tests, where to get
   help. Keep it under ~150 lines; deeper material goes to reference docs.
3. **Standardize docstrings for public APIs.** Every exported function,
   class, or endpoint documents: purpose (one sentence), parameters with
   types and units, return value, errors/raises with conditions, and one
   runnable example. Private helpers get a one-liner or nothing.
4. **Write example-driven docs.** Each concept gets a minimal, complete,
   copy-pasteable example (<= 15 lines) showing the common case first,
   variations after. Prose explains the example — not the reverse.
5. **Keep commands verified.** Every command in docs must have been run
   successfully from a clean state (fresh clone/venv). In CI, run doc
   examples or at least the quickstart (doctest, pytest examples, shell
   smoke).
6. **Version docs with the code.** Doc changes ship in the same PR as the
   behavior change. A PR that changes behavior without touching affected
   docs is incomplete (checklist below).
7. **Review docs like code** with the checklist below — stale docs are
   merged bugs that ship confusion.
8. **Prune on a schedule.** Quarterly: delete docs for removed features,
   mark superseded ADRs (status: superseded → link successor), fix broken
   links.

### Doc-for-code decision table

| Reader's question                            | Doc type           | Lives where             |
|----------------------------------------------|--------------------|-------------------------|
| "What is this and how do I start?"           | README             | Repo/module root        |
| "What are all the options/parameters?"       | Reference          | `/docs` or generated    |
| "Why was it built this way?"                 | ADR                | `/docs/adr`             |
| "What does this function accept/return?"     | Docstring / API ref| In code (generated)     |
| "How do I run or operate this?"              | Runbook            | `/docs/runbooks`        |
| "What changed recently?"                     | Changelog          | `CHANGELOG.md`          |

### Documentation review checklist

- [ ] Quickstart commands executed on a clean setup (note how/date).
- [ ] Examples complete and runnable as shown (no `...` hiding setup).
- [ ] Docstrings updated for every changed public API signature.
- [ ] No duplication: this doc links out instead of restating others.
- [ ] Screenshots/diagrams match the current UI or architecture.
- [ ] Links checked (link checker in CI or a manual pass).
- [ ] Terminology matches the domain language used in the code.

### Docstring micro-example

```python
def retry_failed_webhooks(max_attempts: int = 3, backoff_s: float = 2.0) -> RetryReport:
    """Retry webhooks that failed delivery in the last 24h.

    Args:
        max_attempts: total tries per webhook, including the first. 1-10.
        backoff_s: base delay between tries; doubles each attempt.

    Returns:
        RetryReport with per-webhook outcomes (delivered/failed counts).

    Raises:
        ValueError: if max_attempts is outside 1-10.

    Example:
        >>> retry_failed_webhooks(max_attempts=5).delivered
        42
    """
```

## Decision guidance

| Situation                                    | Action                                                |
|----------------------------------------------|-------------------------------------------------------|
| "Where do I document X?"                     | Answer from the decision table, not taste             |
| Doc contradicts code                         | Code is truth unless the doc states intent — resolve in the same PR |
| Generated API docs available                 | Docstrings stay in code; never hand-copy signatures into markdown |
| Internal tool with 3 users                   | README only; skip reference prose                     |
| ADR decision reversed                        | Mark superseded, link the new ADR — never delete history |
| Onboarding confusion repeats                 | Add the answer to README/reference — not to chat      |

## Verification

- Quickstart executed from a clean state this quarter (date noted in PR).
- CI runs doc examples/quickstart or a link check — at least one automated
  guard.
- Changed public APIs in the last release have matching docstring diffs.
- No duplicated parameter/rule lists across docs (spot-check two docs).

## Failure handling

- Docs drift faster than review catches: shrink scope — fewer, smaller
  docs beat many stale ones; convert verbose prose into examples plus
  reference tables.
- No capacity for example tests: mark examples "verified as of <date>" and
  add a quarterly calendar check.
- Generated docs missing: docstrings in code are the single source; never
  fork signature lists into markdown.

## Limitations

- Docs rot by default; only verification (CI or scheduled) keeps them true.
- Docstring conventions differ per ecosystem — follow
  ../../../standards/documentation-standards.md and tooling as tie-breaker.
- Docs cannot compensate for unintuitive design; if a doc must explain a
  surprising behavior at length, fix the behavior (`refactoring`).

## Completion criteria

- Each new deployable unit has a README with a working quickstart.
- Public APIs documented per the docstring standard, with runnable
  examples.
- Docs reviewed with the checklist in the same PR as the change.
- Verified-commands policy followed (run dates recorded or CI-verified).

## References

- ../../../standards/documentation-standards.md
- ../../../standards/engineering-standards.md
