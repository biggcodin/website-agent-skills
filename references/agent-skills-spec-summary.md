# Agent Skills Specification Summary

Summary of the official Agent Skills specification (https://agentskills.io/,
specification page). This library treats that specification as the primary
compatibility standard. Consult the official page for normative wording.

## Structure

```
skill-name/
├── SKILL.md      # Required: YAML frontmatter + markdown instructions
├── scripts/      # Optional: executable code
├── references/   # Optional: additional docs loaded on demand
└── assets/       # Optional: templates and resources
```

## Frontmatter fields (official)

| Field | Required | Constraints |
|-------|----------|-------------|
| `name` | yes | 1–64 chars; lowercase `a-z`, `0-9`, hyphens only; no leading/trailing/consecutive hyphens; **must match the parent directory name** |
| `description` | yes | 1–1024 chars; states what the skill does **and** when to use it; include trigger keywords |
| `license` | no | License name or reference to bundled license file |
| `compatibility` | no | 1–500 chars; environment requirements (products, packages, network) |
| `metadata` | no | Map of string keys to string values for extra properties |
| `allowed-tools` | no | Space-separated pre-approved tool list (experimental) |

No other frontmatter fields are defined by the spec. Additional properties
MUST go inside `metadata` as string values (this library's convention:
`domain`, `version`, `author`, `tags`, `related`).

## How agents consume skills (progressive disclosure)

1. **Discovery** — agent reads only name + description of every skill.
2. **Activation** — on task match, agent loads the full SKILL.md body.
3. **Execution** — agent follows instructions, loading references/scripts
   only as the procedure directs.

Consequences for authors:
- The description is the routing layer: keyword-rich, unambiguous.
- The SKILL.md body should stay lean (this library targets ≤ ~200 lines);
  depth goes into `references/`.
- File references use **relative paths, one level deep** from SKILL.md.

## Validation

Official reference validator: `skills-ref validate ./my-skill`
(see https://agentskills.io/specification#validation). This repository ships
its own superset validator at `scripts/validate_skills.py` which checks spec
compliance plus internal consistency (links, duplicates, catalog, content
quality).

## Authoring best practices (distilled from official guidance)

1. Ground skills in real expertise and real execution traces, not generic
   advice.
2. Add what the agent lacks; omit what it already knows.
3. Prefer fewer, better-planned instructions; vague instructions cause
   wandering behavior.
4. Descriptions: third person, "Use when..." clause, concrete keywords.
5. Iterate on real tasks; watch where the agent stalls or over-triggers.
