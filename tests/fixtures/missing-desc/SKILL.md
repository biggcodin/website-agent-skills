---
name: missing-desc
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
---

# Missing Description Fixture

Deliberately missing the required description field to prove the validator
catches spec violations.

## When to use

- Only inside the validator test suite.

## When not to use

- Anywhere in the real library.

## Prerequisites

- The validator test runner.

## Procedure

1. Run the test that loads this fixture.
2. Expect a SPEC issue for the missing description.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Testing | use as-is |

## Verification

- Test asserts a SPEC issue exists.

## Failure handling

- If no issue appears, the validator check regressed.

## Limitations

- Invalid by design.

## Completion criteria

- Exercises the required-field check on every test run.
