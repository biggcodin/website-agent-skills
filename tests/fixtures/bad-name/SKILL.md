---
name: completely-different-name
description: >-
  A fixture whose frontmatter name intentionally differs from its directory
  name so that the validator's name-directory equality check is exercised by
  the automated test suite on every run.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: fixture, test
---

# Bad Name Fixture

Deliberately invalid to prove the validator catches name mismatches.

## When to use

- Only inside the validator test suite.

## When not to use

- Anywhere in the real library.

## Prerequisites

- The validator test runner.

## Procedure

1. Run the test that loads this fixture.
2. Expect a NAME issue.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Testing | use as-is |

## Verification

- Test asserts a NAME issue exists.

## Failure handling

- If no issue appears, the validator check regressed.

## Limitations

- Invalid by design.

## Completion criteria

- Exercises the name check on every test run.
