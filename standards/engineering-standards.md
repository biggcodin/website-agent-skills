# Engineering Standards

Shared engineering standards for all skills in this library. Skills reference
this file instead of duplicating its content. When a skill and this file
conflict, the skill's domain-specific rule wins.

## General principles

1. **Correctness first.** A change that works is better than an elegant change
   that does not. Verify behavior before declaring completion.
2. **Smallest change that solves the problem.** Do not refactor unrelated code
   while fixing a bug unless explicitly asked.
3. **Explicit over implicit.** Prefer code whose behavior is obvious from
   reading it over clever abstractions.
4. **Fix root causes, not symptoms.** When a defect is found, identify why it
   was possible before patching the visible effect.
5. **Leave the codebase better.** If a file is touched and a trivial improvement
   is available (naming, dead code removal), apply it — but scope-creep is not
   permitted without agreement.

## Change discipline

- Understand before modifying: read surrounding code and callers of anything
  being changed.
- Preserve existing public behavior unless the task explicitly changes it.
- Keep commits/deliverables focused; separate behavioral changes from
  formatting or mechanical changes.
- Never commit secrets, credentials, tokens, or local environment files.

## Naming

- Names reveal intent: `retryDelayMs`, not `rd` or `temp2`.
- Booleans read as predicates: `isActive`, `hasAccess`.
- Functions are verbs; classes and types are nouns.
- Avoid abbreviations unless the domain makes them unambiguous (`url`, `id`).

## Error handling

- Fail fast on programmer errors; handle recoverable errors explicitly.
- Never swallow exceptions silently. Log or propagate with context.
- Error messages state what failed, why, and what to do next.
- Validate at boundaries (user input, network, file system); trust internal
  types after validation.
- Return typed/structured errors for programmatic handling where the language
  supports it.

## Documentation expectations

- Public interfaces carry usage documentation.
- Non-obvious decisions carry a short "why" comment linking to context when
  available.
- README-level docs describe setup and usage; docs/ describes architecture and
  process. See [documentation standards](documentation-standards.md).

## Verification baseline

Before declaring any engineering task complete:

- [ ] The primary requirement is demonstrably satisfied.
- [ ] Automated checks (lint, type check, tests) pass in the target scope.
- [ ] Edge cases named in the task are handled or explicitly documented as
      out of scope.
- [ ] No debug artifacts (console.log, print, commented-out code) remain.
- [ ] New dependencies are justified and recorded.

## Dependency policy

- Prefer standard library and existing in-repo utilities.
- New external dependencies require: clear justification, permissive license,
  active maintenance, and no known unpatched critical vulnerabilities.
- Pin versions and record why the dependency exists.

## Cross-cutting standards

- [Security standards](security-standards.md) — applies to all code and review.
- [Testing standards](testing-standards.md) — applies to all test work.
- [Code review standards](code-review-standards.md) — applies to all review.
- [Documentation standards](documentation-standards.md) — applies to all docs.
