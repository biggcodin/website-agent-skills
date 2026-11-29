# Testing Standards

Shared testing baseline for all QA and testing skills.

## Test strategy pyramid

- **Unit tests** — many, fast, isolated (seconds). Cover business logic,
  edge cases, error paths.
- **Integration tests** — moderate count. Cover module boundaries, data
  access, API contracts.
- **End-to-end tests** — few, durable. Cover critical user journeys only.
- Manual/exploratory testing complements, never replaces, the pyramid.

## What makes a good test

1. **Tests behavior, not implementation.** Refactoring must not break tests.
2. **Deterministic.** No dependence on wall-clock time, network, random
   without seeds, or execution order.
3. **Self-explanatory failure.** The test name and assertion message identify
   what broke: `test_checkout_rejects_expired_card`, not `test_7`.
4. **Arrange-Act-Assert** structure, one logical assertion cluster per test.
5. **Independent.** Any test can run alone or in any order.

## Coverage discipline

- Coverage is a smoke detector, not a target: 100% coverage of trivial code
  says nothing; 0% coverage of payment logic is negligence.
- Untestable code is a design smell — fix the design before forcing tests.
- Every bug fix ships with a regression test that failed before the fix.

## Test data

- Builders/factories over verbose literals; fixtures represent realistic
  domain cases including boundary values (empty, one, many, huge, invalid,
  unicode, past/future dates).
- Never test against production data or real third-party services.

## Flaky test policy

- Quarantine flakes immediately (mark and skip) so the suite stays trusted.
- Fix or delete quarantined tests within the sprint; a permanent quarantine
  is a bug.
- Common causes: shared state, timing sleeps (replace with condition polling),
  unordered collections, real network.

## CI expectations

- Full unit + integration suite runs on every push, under 10 minutes.
- E2E suite runs on PRs to main and before releases.
- Failed CI on main is a stop-the-line event.

## Bug report format

```
## Bug: <short title>
- Environment: (version, platform, config)
- Steps to reproduce: minimal, deterministic
- Expected: 
- Actual:
- Evidence: log lines, screenshot, failing test
- Severity: blocker/critical/major/minor
- Suspected root cause / area:
```

## Definition of tested

- [ ] Happy path covered.
- [ ] Each named edge case covered (boundaries, empty, invalid input).
- [ ] Error paths assert observable behavior, not just "does not throw".
- [ ] Regression test exists for each fixed bug.
- [ ] Suite passes locally and in CI.
