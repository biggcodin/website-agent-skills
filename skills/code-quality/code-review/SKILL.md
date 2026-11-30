---
name: code-review
description: >-
  Reviews code changes for correctness, security, clarity, and test coverage,
  producing severity-tagged findings (blocker/major/minor/nit/question) and a
  clear verdict with explicit rules for approve, comment, or request-changes.
  Use when asked to review a PR, a diff, a branch, or specific files before
  merge.
license: MIT
metadata:
  domain: code-quality
  version: "1.1.0"
  author: website-agent-skills
  tags: code-review, quality, collaboration, reviewer-contract, authorization-sweep
  related: refactoring, clean-code, technical-debt, documentation-practices, unit-integration-testing
---

# Code Review

Reviews changes so that defects, security issues, and unclear design are
caught before merge — with findings the author can act on, severities that
signal what must change, and a verdict that follows rules instead of mood.

## When to use

- Asked to review a PR, diff, branch, or files before merge.
- Serving as the required approver on a merge gate.
- Re-reviewing changes after fixes were pushed.

## When not to use

- Deep security review of authentication, injection, or crypto code — that
  is a separate pass using the `secure-code-review` skill in the security
  domain; record its findings here under severity.
- Re-architecting working code beyond the change's scope — capture as
  items in the `technical-debt` register instead.
- Line-by-line reading of generated or boilerplate files — sample and move
  on.

## Prerequisites

- The change states its intent (PR description or linked issue).
- CI status available (build, tests, linters) — review after CI, not
  instead of it.
- Standards: ../../../standards/code-review-standards.md and
  ../../../standards/engineering-standards.md.

## Procedure

1. **Understand intent first.** Read the description and linked issue;
   restate the goal in one sentence. If you cannot, the PR is not
   reviewable yet — ask for intent before line comments.
2. **Size the review.** Review up to ~400 changed lines of code in one
   pass; quality drops sharply beyond that. Larger diffs: review
   commit-by-commit or module-by-module, or ask for a split (hard limit
   ~800 lines before a split request is mandatory).
3. **Read tests before the diff.** Tests state the intended behavior; then
   judge the implementation against that stated behavior.
4. **Review along four axes, in order:**
   - *Correctness*: logic errors, edge cases, concurrency, data handling,
     error paths. Trace one concrete input through the change by hand.
     Loop boundaries get an explicit walk: for every `range(len(x))`-style
     loop, name the first and last processed element — an off-by-one that
     silently skips the final item is a Blocker (silent data loss).
     A variable reused for two unrelated meanings in one function is a
     finding (Minor; Major when units or types differ) — so is a comment
     that restates the code instead of the reason.
   - *Security*: injection, authn/authz changes, secrets, unsafe
     deserialization, permission checks on new endpoints. Deep pass →
     `secure-code-review`. Authorization depth is explicit: for every
     new/changed endpoint, name the exact permission check (role, agent,
     ownership) — `@login_required` is authentication, not authorization;
     a money-moving or state-changing endpoint with only a login gate is
     at least Major.
   - *Clarity*: naming, function shape, misleading comments, dead code,
     consistency with surrounding style. Parameters accepted but never
     read (or always overridden by defaults while callers send real
     values) are Question-severity findings — they create a silent
     contract mismatch between callers and the implementation.
   - *Coverage*: do tests assert the new behavior plus at least one edge?
     Missing tests are findings, not suggestions — "the existing suite
     passes" does not cover a new branch.
5. **Tag every finding with a severity** (definitions below). One topic,
   one comment — never repeat the same finding per line. Each finding
   quotes the exact offending construct from the diff — a paraphrase is
   not evidence.
6. **Apply the verdict rules** (table below). The verdict is computed from
   open severities, not from impression.
7. **Write the report** (format below) when reviewing outside a PR system;
   inline comments follow the same per-comment rules.
8. **Re-review fixes only against the findings.** New unrelated issues go
   to a follow-up ticket unless they are blockers.

### Severity definitions

| Severity | Meaning                                            | Merge rule                        |
|----------|----------------------------------------------------|-----------------------------------|
| Blocker  | Bug, security hole, data loss, broken build        | Must fix before merge             |
| Major    | Likely future bug, missing tests, design conflict  | Fix or obtain explicit waiver     |
| Minor    | Clarity, small duplication, naming                 | Fix if trivial, else follow-up    |
| Nit      | Style/formatting the formatter should own          | Optional                          |
| Question | Genuine uncertainty about intent or behavior       | Must be answered; may not block   |

Calibration: a bug that silently skips, corrupts, or miscalculates data
on valid input (e.g. an off-by-one that drops the last record of a bulk
operation) is a Blocker — silent data loss, not a Minor.

### Verdict rules

- Any open Blocker → **Request changes**.
- No blockers, >= 1 unresolved Major → **Request changes** (Approve only
  with a written waiver from the change owner).
- Only Minor/Nit/Question remain, and Questions are answered → **Approve**.
- Nothing beyond notes → **Approve**, with a one-line summary of intent.

### Reviewer contract

The reviewer is read-only: findings and reasoning, no direct edits, no
nested review delegation. Findings stay grouped by axis — never merge or
re-rank a Correctness finding against a Clarity one; severity is judged
within its axis. A documented repo standard always beats personal
preference ("the team's lint config wins"). When a change's intent is
unclear, add a Question instead of guessing intent. End the report with
a "Declined to judge" list: areas outside the reviewer's competence or
context (e.g. domain correctness, visual design) named explicitly, so
silence is never mistaken for approval.

### Tone rules

- Review the code, never the person: "this loop drops the last element",
  not "you forgot the last element".
- Prefer questions over orders when intent is unclear.
- Every blocking finding states the concrete failure it prevents.
- Mark optional items clearly ("nit:", "optional:") so the author can triage.
- Say what is good when it genuinely is — signal what should be kept.

### Report format

- **Verdict:** approve / comment / request-changes (name the rule applied).
- **Intent as understood:** one sentence.
- **Findings:** list of `severity — file:line — issue — suggested fix`.
- **Coverage note:** tests present/missing for the new behavior.
- **Follow-ups:** items deliberately deferred to tickets.

## Decision guidance

| Situation                                    | Action                                     |
|----------------------------------------------|--------------------------------------------|
| PR has no description or linked intent       | Request intent before detailed review      |
| Diff > 800 lines                             | Require split or review per commit         |
| Formatter/linter issues in the diff          | One nit; then automate the formatter       |
| Disagreement on design                       | Two options max, decide in one thread/sync |
| Author unresponsive 2+ days                  | Escalate to lead; never self-approve       |
| Change touches payments/auth/data deletion   | Blocker-level scrutiny + security pass     |

## Verification

- Every finding has severity, location, a concrete suggestion, and quotes
  the exact construct; findings trace to the diff, description, or CI
  output — a suspicion you cannot locate in the change is a Question,
  not a Major.
- Loop bounds and iteration completeness on touched collections were
  traced by hand (first and last iteration) before grading severity.
- Verdict follows the rules table, and the applied rule is stated.
- Questions were answered or ticketed before merge.
- CI green at approval time; approval not older than the last push
  (re-review after new pushes).

## Failure handling

- Reviewer blocked by missing context: stop and request context — guessing
  produces false findings.
- Author pushes mid-review: re-diff; restart the pass if core files changed.
- Review stalls the team: time-box first response to one business day and
  escalate per the standards; never let a perfect review block a release.

## Limitations

- Review is sampling, not proof: it complements tests and CI, never
  replaces them.
- Reviewers favor obvious bugs; systematic risks need the security pass and
  static analysis.
- Nit-heavy reviews erode trust — keep nits to a few per review, maximum.

## Completion criteria

- Verdict delivered with the applied rule stated, or the review explicitly
  handed off.
- All Blocker/Major findings resolved or waived in writing.
- Follow-up items ticketed with owners.
- Review record (comments or report) attached to the change.

## References

- ../../../standards/code-review-standards.md
- ../../../standards/engineering-standards.md

## Method provenance

Reviewer-contract, per-axis findings, repo-standard-wins and
declined-to-judge methods re-expressed from mattpocock/skills
`engineering/code-review` (MIT, commit 255351f); all wording original.
