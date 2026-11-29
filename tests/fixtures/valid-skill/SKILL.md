---
name: valid-skill
description: >-
  A minimal well-formed skill fixture used to verify the validator's happy
  path. It contains all required sections and follows every frontmatter rule
  defined by the official Agent Skills specification and this repository.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: fixture, test
  related:
---

# Valid Skill Fixture

A deliberately well-formed example used by the test suite.

## When to use

- When a fixture demonstrating correct structure is needed in tests.

## When not to use

- Never: this is a test fixture, not a real skill.

## Prerequisites

- None.

## Procedure

1. Load this file in a test.
2. Assert that validation produces no issues beyond the name-directory
   mismatch (the fixture directory name intentionally differs).
3. Use the result in test assertions.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Writing tests | reuse this fixture |

## Verification

- The test suite passes with this fixture.

## Failure handling

- If validation fails unexpectedly, compare against the checklist in the
  authoring reference.

## Limitations

- Minimal content; not an example of rich skill design.

## Completion criteria

- Serves as a stable regression anchor for validator changes.

## Quality criteria

- Structure follows the checklist in the authoring reference.
- Frontmatter contains only specification fields.
- Body length stays within the documented range so the fixture also
  exercises the happy path of the body length check.

## Tools and resources

- Validator: `python3 scripts/validate_skills.py`
- Catalog: `python3 scripts/generate_catalog.py`
- Checklist: the skill authoring reference at the repository root.

## Expected deliverables

- A stable fixture that produces zero validator issues (aside from the
  intentional name-directory mismatch that the test excludes).

## Decision-making notes

- If the validator adds new checks, update this fixture rather than
  relaxing the test.

## Security considerations

- None: static content, no scripts.

## Completion criteria

- Test suite passes with this fixture unchanged.

## Usage example

```python
from validate_skills import validate_skill
issues = []
validate_skill(path, root, issues)
assert issues == []
```

## Maintenance notes

- Reviewed whenever the validator changes.
- Owned by the repository maintainers.

## Version history

- 1.0.0 — initial fixture with full happy-path coverage.
