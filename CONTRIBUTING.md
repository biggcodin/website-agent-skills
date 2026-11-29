# Contributing

Thanks for contributing skills to this library. The rules below keep the
library consistent, spec-compliant, and maintainable.

## Before you write

- Read the [architecture](docs/architecture.md) and the
  [skill authoring checklist](references/skill-authoring-checklist.md).
- Check the [catalog](docs/skill-catalog.md) for an existing skill covering
  your idea — extend it rather than duplicating it.
- One skill = one responsibility. If yours needs "and", consider two skills.

## How to add a skill

1. **Create the directory**: `skills/<domain>/<skill-name>/SKILL.md`.
   `<skill-name>` must be lowercase a-z/0-9/hyphens, no
   consecutive/leading/trailing hyphens, ≤ 64 chars, and identical to the
   frontmatter `name`.
2. **Write the frontmatter** — only these fields:

   ```yaml
   ---
   name: your-skill-name
   description: >-
     What the skill does and when to use it, with trigger keywords.
     80-1024 characters.
   license: MIT
   metadata:
     domain: your-domain
     version: "1.0.0"
     author: your-github-handle
     tags: tag1, tag2
     related: other-skill, another-skill
   ---
   ```

   No other top-level fields are allowed (official spec compliance). Extra
   properties go inside `metadata` as strings.

3. **Write the body** (80-260 lines): purpose, when to use / when not to
   use, prerequisites, numbered procedure with decision points, decision
   guidance table, verification, failure handling, limitations, completion
   criteria. Be concrete: thresholds, commands, formats — no filler.
4. **Supporting files only when they earn their place**: deep material goes
   in `references/*.md` (one level deep, linked from SKILL.md). No orphan
   files, no placeholders.
5. **Link shared standards** instead of copying them
   (`../../../standards/<file>.md`).
6. **Validate**:

   ```bash
   python3 scripts/validate_skills.py      # must exit 0
   python3 scripts/generate_catalog.py     # commit the regenerated catalog
   python3 -m unittest discover -s tests   # tests must pass
   ```

7. **Add a CHANGELOG.md entry** under Added.
8. **Open a PR** with: the skill, the regenerated catalog, the changelog
   entry, and a short eval note — how you tested the skill on 2-3 real
   tasks (what worked, what stalled).

## Adding agents or workflows

Use [templates/agent-template.md](templates/agent-template.md) and
[templates/workflow-template.md](templates/workflow-template.md). Agents
must select skills from the existing library; workflows coordinate existing
skills without duplicating their procedures. Keep the count purposeful.

## Editing existing skills

- Preserve the skill's `name` (it is the contract).
- Keep descriptions keyword-rich; trigger quality is the routing layer.
- Version bump in `metadata.version` + CHANGELOG entry under Changed.
- If you fix a bug in a skill's procedure, note what task exposed it.

## Quality requirements (reviewers check these)

- **Actionable**: an agent can execute the procedure without guessing.
- **Specific**: numbers, commands, thresholds; no vague "best practices".
- **Original**: no copied text from third-party sources; concepts with
  attribution discussion go to docs/source-mapping.md.
- **Ethical**: security skills enforce authorization/scope; SEO skills
  comply with spam policies; content claims are evidence-labeled.
- **Lean**: body within budget; depth delegated to references.

## Validation gates in CI

Every PR runs the validator and the test suite
([.github/workflows/validate.yml](.github/workflows/validate.yml)). A PR
cannot merge with failing checks. Manual review covers what automation
cannot: judgment, precision, and usefulness.

## Commit discipline

- One skill (or one coherent change) per PR where practical.
- Never commit secrets, tokens, or local environment files.
- Skill + catalog + changelog changes ship together.
