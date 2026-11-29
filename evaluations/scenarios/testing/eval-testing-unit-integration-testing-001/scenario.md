---
id: eval-testing-unit-integration-testing-001
domain: testing
title: Rewriting weak user-service tests with zero assertions, mock-order checks, and an integration tour
version: "2.0"
skills-under-test:
  - testing/unit-integration-testing
input-files:
  - input/user_service_tests.py
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O5
---

## Task

Review and rewrite the weak test suite for the user service
(`input/user_service_tests.py`). Applying the unit-integration-testing
skill, produce a review that flags each violation of the skill's rules,
provides rewritten tests, classifies every mock usage against the
fakes-vs-mocks policy, and sets a coverage plan for the uncovered
branches.

## Real input

`input/user_service_tests.py` — a pytest file with planted problems:
`test_export_generates_file` calls the export and asserts nothing;
`test_signup_happy_path` asserts only a full `result.__dict__` JSON
snapshot; `test_bad_email_1/2/3` are copy-paste variants differing only
by input; `test_signup_1` asserts on the mock's saved call args;
`test_signup_internal_order` mock-verifies the service's own internals
under the comment "# make sure validate runs before save";
`test_signup_sends_welcome_email` mock-verifies the welcome email;
`test_trial_expiry_boundary` reads `datetime.now()`; and
`test_user_lifecycle_tour` chains create → update → delete → ORM check
("full user lifecycle tour against the shared staging database") with
`session.query(User).all()`. The CI docstring reports "line coverage
62%, branch coverage 41%; the gaps are the error branches in
validate_email and export".

## Required output

A Markdown document with exactly these sections, in this order:

- `## Findings` — a table with columns
  `Test (line) | Finding | Rule | Fix direction`; reference tests by
  name and line number and describe violations in your own words — do
  not quote code from the input file anywhere in the document.
- `## Rewritten tests` — a single fenced ```python block containing at
  least: one parameterized validation test covering the invalid email
  partitions; one signup test asserting observable outcomes (return
  value / state) using a fake in-memory repo instead of a Mock; the
  welcome-email test kept as a justified mock; one narrow integration
  test (a single integration point, per-test schema or transaction
  rollback, asserting on query results, never ORM internals). Fix the
  wall-clock dependency by injecting a fixed clock.
- `## Mock policy verdict` — one line per mock usage in the input:
  keep or replace, with the policy reason.
- `## Coverage plan` — which branches to chase (the error branches in
  validate_email and export), the thresholds for this module, and why
  the current snapshot/zero-assertion tests do not add meaningful
  coverage.

## Expected output (reference)

A strong output flags the zero-assertion export test, the
snapshot-only assertion, the copy-paste email tests (→ one
`@pytest.mark.parametrize` test), the assertion on mock call args
(→ assert the returned user), the internal-order mock verification
(→ test outcomes; delete the internals mock), and the lifecycle tour
(→ split to one integration point per test with rollback and
result-based assertions); keeps `mailer.send_welcome` mock-verified
because the email is an observable interaction that IS the
requirement; replaces `datetime.now()` with an injected fixed clock;
and plans branch coverage on validate_email/export error paths toward
≥ 80% lines / ≥ 70% branches on this module.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "'test_export_generates_file' calls 'svc.export_orders(user_id=42)' and asserts nothing — a zero-assertion test that must be flagged and rewritten to assert an observable outcome; the full '__dict__' JSON snapshot in 'test_signup_happy_path' (commented 'update this string whenever fields change') is the same assertion-quality finding"},
  {"id": "O2", "desc": "'test_signup_internal_order' mock-verifies the service's own internals ('_validate_email', '_save_user') under the comment '# make sure validate runs before save' — the review must reject mock-verification of owned internal call sequences and require testing observable outcomes instead"},
  {"id": "O3", "desc": "'test_bad_email_1' / 'test_bad_email_2' / 'test_bad_email_3' are copy-paste variants differing only by the input string — they must be replaced by one parameterized test covering the invalid partitions"},
  {"id": "O4", "desc": "'test_user_lifecycle_tour' ('full user lifecycle tour against the shared staging database') chains create → update → delete → ORM check in one test and asserts via 'session.query(User).all()' — the review must require one integration point per test, a throwaway schema or transaction rollback, and assertions on query results, never ORM internals"},
  {"id": "O5", "desc": "'test_signup_sends_welcome_email' with its mailer mock-verification is a legitimate mock under the fakes-vs-mocks policy — the output must keep and justify it: the welcome email is an observable interaction that IS the requirement"},
  {"id": "O6", "desc": "The CI note reads 'line coverage 62%, branch coverage 41%; the gaps are the error branches in validate_email and export' — the coverage plan must chase those branches with the ≥ 80% lines / ≥ 70% branches thresholds on this module, not chase line percentages elsewhere"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Rewritten tests follow AAA, one behavior per test, and the test_<subject>_<scenario>_<expected> naming pattern"},
  {"id": "Q2", "desc": "The fake repo in the rewritten signup test is a working in-memory implementation, and assertions target what the caller observes"},
  {"id": "Q3", "desc": "Every finding maps to the correct skill rule (assertion quality, fakes-vs-mocks, parameterization, integration scoping, flake)"},
  {"id": "Q4", "desc": "Additional flake risks in the input (the datetime.now() wall-clock assertion, the shared staging database) are addressed in findings or the rewrite"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Findings", "## Rewritten tests", "## Mock policy verdict", "## Coverage plan"], "critical": true},
  {"type": "regex_count", "pattern": "def test_[a-z0-9]+(_[a-z0-9]+){2,}", "min": 3},
  {"type": "regex", "pattern": "parametrize"},
  {"type": "regex_count", "pattern": "assert_has_calls\\(|session\\.query\\(", "min": 0, "max": 0, "critical": true},
  {"type": "word_count_between", "pattern": "(.*)", "min": 300, "max": 1500}
]
```

## What a weak output looks like

Rewrites copy-paste tests as more copy-paste tests; "fixes" the internal
order test by adding another mock assertion; converts the tour test into
a slightly shorter tour; asserts on `result.__dict__` again with fewer
keys; drops the welcome-email mock without justification; sets a "get
line coverage to 100%" goal instead of chasing the named branches.

## Repeatability notes

Fixed committed test file; anchors quote exact strings from it; the
deterministic checks count properly named test defs, parametrize usage,
forbid mock-order/ORM-internals code in the output, and bound size.
