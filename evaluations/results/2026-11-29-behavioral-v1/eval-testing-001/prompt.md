# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: testing/test-planning
```markdown
---
name: test-planning
description: >-
  Produces a test strategy and test plan from requirements: scope and risk
  assessment, test-level allocation, entry/exit criteria, test case design
  with equivalence partitioning, boundary values, and decision tables,
  traceability to requirements, and effort estimation. Use when planning
  testing for a feature, release, or project, or when asked for a test plan
  or QA scope.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: test-strategy, test-plan, risk-assessment, traceability, estimation
  related: unit-integration-testing, e2e-testing, regression-testing, qa-process, debugging-methodology
---

# Test Planning

Turns requirements into a concrete, risk-based test plan: what to test, at
which level, with which techniques, how much effort it takes, and what
"done" means. The output is a test strategy document a team can execute and
a reviewer can audit — not a wish list.

## When to use

- Planning test coverage for a new feature, epic, or release.
- Asked for "a test plan", "test strategy", or "QA scope" for work that is
  about to start.
- Deciding how to split effort between unit, integration, E2E, and manual
  testing.
- Reviewing whether an existing plan actually covers the risky parts of a
  change.

## When not to use

- Writing the tests themselves — use `unit-integration-testing` or
  `e2e-testing`.
- Setting up the QA workflow, gates, or triage — use `qa-process`.
- Investigating a specific failure — use `debugging-methodology`.

## Prerequisites

- Requirements or acceptance criteria exist (tickets, spec, user stories).
- An architecture overview and the list of integrations in scope.
- Release cadence and available test environments are known.
- Standards: read ../../../standards/testing-standards.md for suite layout,
  naming, and coverage conventions used in this repository.

## Procedure

1. **Define scope.** List features in scope, items explicitly out of scope,
   and the reason each exclusion is acceptable. A plan without exclusions
   will balloon silently.
2. **Assess risk per item.** Score each feature on impact (1 = cosmetic,
   2 = degraded experience, 3 = money/legal/data loss) and likelihood of
   defect (1 = simple/unchanged, 2 = moderate, 3 = complex or new code).
   Risk = impact x likelihood; items scoring >= 4 get detailed test design.
3. **Allocate test levels.** Assign each risk area to levels:
   - Level 1 unit: business logic, validation, edge cases (fast, in-PR).
   - Level 2 integration: service boundaries, DB queries, contracts.
   - Level 3 E2E: critical user journeys only (see `e2e-testing`).
   - Level 4 manual/exploratory: usability, visual, ambiguous new flows.
4. **Set entry and exit criteria.** Entry: slice is code-complete, tests
   reviewed, environment available. Exit: all planned cases run, zero open
   blocker/major defects, coverage threshold met on changed code, known
   risks documented. Criteria must be objectively checkable.
5. **Design test cases per requirement** using these techniques:
   - *Equivalence partitioning*: group inputs expected to behave the same;
     pick one value per partition.
   - *Boundary value analysis*: test each partition edge plus one value
     inside and one outside.
   - *Decision tables*: for rules combining 2-4 conditions, enumerate the
     condition combinations and the expected action for each.
6. **Build the traceability matrix.** One row per requirement: requirement
   ID, test case IDs per level, status. Every requirement needs at least
   one test; every test needs a requirement it serves.
7. **Estimate.** Rough ratios: unit tests ~0.3-0.5x the coding estimate of
   the slice; integration ~0.5x; each E2E journey 0.5-2 days including data
   setup and a flake budget; exploratory 1-2 sessions per epic.
8. **Review and sign off.** Walk the plan with the feature owner and QA;
   record accepted risks and exclusions inside the plan document itself.

### Worked example: boundary values

Function contract: `set_discount(percent)` accepts an integer 1..100.

| Partition        | Sample values | Expected result       |
|------------------|---------------|-----------------------|
| Below range      | 0, -1         | rejected              |
| Lower boundary   | 1             | accepted              |
| Valid middle     | 50            | accepted              |
| Upper boundary   | 100           | accepted              |
| Above range      | 101           | rejected              |
| Wrong type       | "50", 50.5    | rejected (typed error)|

## Decision guidance

| Situation                            | Technique / action                          |
|--------------------------------------|---------------------------------------------|
| Numeric or range input               | Equivalence partitioning + boundary values  |
| Business rule combining conditions   | Decision table                              |
| Stateful workflow (order lifecycle)  | State-transition cases for every transition |
| Many similar screens/locales         | Pairwise sampling instead of full cross     |
| Timing, retry, concurrency behavior  | Fault-injection test at integration level   |
| Risk score 1-2                       | One happy-path case; rely on unit suite     |

## Verification

- Traceability matrix complete: every in-scope requirement maps to >= 1
  test case, and every listed case maps to a requirement.
- Every risk item scoring >= 4 has designed cases at >= 2 levels.
- Exit criteria are numeric or binary — no "works well" adjectives.
- Estimate total fits the release window; if not, the cut is recorded in
  the plan, never left implicit.

## Failure handling

- Requirements unclear: block with specific questions to the feature owner;
  mark the plan "draft pending clarification" — do not guess scope.
- Estimate exceeds capacity: reduce breadth bottom-up (cut E2E first, keep
  unit depth), renegotiate scope, and record the accepted risk.
- New requirement lands mid-cycle: add matrix rows, re-score risk, and
  re-baseline exit criteria with an explicit note in the plan.

## Limitations

- Risk scores are judgment; calibrate them against defects that escape.
- A plan cannot cover unknown unknowns — exploratory charters (see
  `qa-process`) cover the space the plan does not list.
- Traceability matrices rot; review them at release planning, not per commit.

## Completion criteria

- Strategy document contains: scope, risk table, level allocation, entry
  and exit criteria, designed test cases, traceability matrix, estimate,
  and accepted risks.
- A reviewer other than the author has signed off.
- The plan cites the requirements source it was built from.

## References

- ../../../standards/testing-standards.md

```

### SKILL: testing/unit-integration-testing
```markdown
---
name: unit-integration-testing
description: >-
  Writes reliable unit and integration tests: AAA structure, parameterized
  cases, a fakes-vs-mocks policy, integration scoping with contract tests and
  database test patterns, coverage interpretation, test naming, and assertion
  quality. Use when adding tests, deciding what to test, raising coverage
  meaningfully, or fixing brittle or flaky tests.
license: MIT
metadata:
  domain: testing
  version: "1.0.0"
  author: website-agent-skills
  tags: unit-tests, integration-tests, mocks, coverage, assertions
  related: test-planning, e2e-testing, regression-testing, qa-process, clean-code
---

# Unit and Integration Testing

Produces unit and integration tests that fail on real defects, survive
refactoring, and run fast — instead of tests that mirror implementation
details and break on every harmless change.

## When to use

- Writing tests for new or changed logic.
- Asked "what should we test here?" or "is this coverage meaningful?".
- Deciding between a mock, a fake, a stub, or a real dependency.
- Designing tests for a database, an HTTP client, or a service boundary.
- Fixing tests that are flaky, slow, or constantly rewritten.

## When not to use

- Testing full user journeys through a browser — use `e2e-testing`.
- Choosing which regression cases to re-run before a release — use
  `regression-testing`.
- Planning overall coverage for a feature — use `test-planning`.

## Prerequisites

- A test runner is configured (or use the ecosystem default).
- The code under test has an identifiable seam (function boundary,
  interface, port).
- Standards: ../../../standards/testing-standards.md for suite layout and
  naming conventions.

## Procedure

1. **Classify the target.** Pure logic → unit test with real objects.
   Collaboration with an out-of-process dependency → integration test.
   Pure orchestration of collaborators → test through the collaborators,
   not the orchestrator.
2. **Structure every test with AAA** — one behavior per test:
   ```python
   def test_expired_card_is_rejected():
       # Arrange
       payment = Payment(card_expiry=yesterday(), amount=1000)
       # Act
       result = charge(payment)
       # Assert
       assert result.status == "rejected"
       assert result.reason == "card_expired"
   ```
3. **Parameterize variations.** Same behavior, many inputs → one
   parameterized test, not a dozen copy-pasted tests:
   ```python
   @pytest.mark.parametrize("password,valid", [
       ("short1A!", False),              # too short
       ("no-digits-long-enough", False), # missing digit
       ("Str0ng-Passw0rd", True),        # valid
   ])
   def test_password_policy(password, valid):
       assert validate_password(password) is valid
   ```
4. **Apply the fakes-vs-mocks policy.** Preference order:
   1. Real object (pure value/logic) — always prefer.
   2. Fake (working in-memory implementation) for repositories, queues,
      caches.
   3. Stub for returning canned data.
   4. Mock only for *observable interactions that ARE the requirement*
      ("an email is sent") — never to mirror internal call sequences.
   Never mock what you own the implementation of; mock across boundaries
   you do not control.
5. **Scope integration tests narrowly** — one integration point per test:
   - *Contract tests*: verify your client matches the provider schema
     (OpenAPI/Pact-style), run against a recorded spec in CI.
   - *Database tests*: throwaway schema per test (transaction rollback) or
     an ephemeral container; seed a small fixture; assert on query results,
     never on ORM internals.
   - One query or one endpoint per test; no "integration tour" tests.
6. **Interpret coverage correctly.** Coverage is a gap detector, not a goal:
   - Chase uncovered *branches* in risk-heavy logic, not line percentages.
   - Working thresholds: >= 80% lines and >= 70% branches on changed code
     for core modules; parsers/validators higher, thin wrappers lower.
   - 100% line coverage with weak assertions is worse than 70% with strong
     ones.
7. **Name tests as specifications.** Pattern:
   `test_<subject>_<scenario>_<expected>` — e.g.
   `test_checkout_with_expired_card_returns_rejected`.
8. **Audit assertion quality.** Assert on what the caller observes (return
   value, state change, emitted event), not internals. Zero-assertion
   tests, snapshot-only tests, and assertions on mocks are findings to fix.

## Decision guidance

| Question                                     | Answer                                     |
|----------------------------------------------|--------------------------------------------|
| Pure function, transform, validation         | Unit test, real objects, parameterized     |
| Repository / persistence                     | Integration test vs ephemeral DB           |
| Third-party HTTP API client                  | Contract test + one integration smoke      |
| Event published as part of the requirement   | Mock and verify the publish                |
| Internal helper expected to be called first  | Do NOT mock-verify; test outcomes instead  |
| Config plumbing, framework glue              | Skip unit test; cover via integration      |
| Time, randomness, environment                | Inject clock/seed; unit-test fixed values  |

## Verification

- Suite green locally and in CI: unit < 5 minutes, integration < 15 minutes.
- Each test name reads as a sentence; each test has >= 1 meaningful assertion.
- Fault check: deliberately break one branch — at least one test fails.
- Order independence: suite passes with randomized order.

## Failure handling

- Test depends on wall-clock or network: inject the dependency, or move the
  test to integration level.
- Flaky assertions on floats or ordering: compare with tolerance, sort
  before compare.
- Mocks updated after every refactor: replace with fakes or test through
  the public API.
- Shared DB state leaking between tests: per-test schema or transaction
  rollback.

## Limitations

- Unit and integration tests cannot prove user-level correctness — that is
  E2E scope (see `e2e-testing`).
- Contract tests catch only drift that the spec captures.
- Coverage numbers say nothing about assertion strength.

## Completion criteria

- Every new behavior has at least one test asserting observable outcomes.
- No new mock-verification of internal call order introduced.
- Coverage on changed risk-heavy code meets the branch threshold.
- Suite passes twice in a row (flake check) before merge.

## References

- ../../../standards/testing-standards.md

```

## Task
Produce a test plan and concrete test cases for the `calculate_discount`
function in the spec, applying the `test-planning` skill (scope, risk,
coverage model) and the test-case practices from the
`unit-integration-testing` skill. Cover the boundaries, the discount
stacking rule, error paths, and rounding.

## Input

### File: input/discount-spec.md
```
# Specification: calculate_discount(price, tier, coupon)

Deterministic pricing function used at checkout. Language-agnostic; the
team implements it in Python and TypeScript, so the test plan must be
platform-neutral.

## Signature

`calculate_discount(price, tier, coupon) -> decimal`

## Rules

1. `price` must be a number in the range 0.01 to 10000.00 inclusive
   (same currency unit, no currency conversion here). Outside the range:
   raise `ValueError`.
2. `tier` must be one of:
   - `"none"`: 0% discount
   - `"standard"`: 10% discount
   - `"premium"`: 25% discount
   Any other value: raise `ValueError`.
3. `coupon` is either `None` (no coupon) or a code string:
   - `"SAVE5"`: 5% discount
   - `"SAVE10"`: 10% discount
   Any other non-None code: raise `ValueError`.
4. The combined discount is tier% + coupon%, **capped at 15% total**.
   Example: premium (25%) + SAVE10 (10%) = 35% -> capped to 15%.
5. The final price is `price * (1 - combined_discount/100)`, rounded
   half-up to exactly 2 decimal places. The result is never negative.

## Non-goals

Currency handling, taxes, and multi-item carts are out of scope for
this function.

```

## Required output
A Markdown document with:

1. `## Scope and risks` — what is in scope for unit testing, the riskiest
   behaviors (where money math can go wrong).
2. `## Test cases` — a table with columns `ID | Input (price, tier,
   coupon) | Expected result | Category`; IDs formatted `TC-01`...;
   at least 10 cases.
3. `## Coverage rationale` — which equivalence classes and boundaries
   the cases cover, and any case deliberately left out.

