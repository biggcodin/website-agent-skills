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
     never on ORM internals. The test drives the integration point's
     public API (repository or service method); it does not reach into the
     ORM session directly — raw `session.query(...)` in a rewritten test
     is itself the anti-pattern being removed.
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
9. **Self-scan the rewrite.** Before delivering, scan the rewritten block
   for the exact anti-patterns the review forbids (mock-order assertions,
   raw ORM session queries, snapshot asserts) — none may remain.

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
