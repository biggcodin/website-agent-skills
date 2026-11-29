# Architecture

This document explains the repository architecture: the design decisions,
how the pieces fit together, and why.

## Goals

1. **Strict Agent Skills compatibility** — every skill works with any
   agent that implements the official specification (agentskills.io).
2. **Progressive disclosure** — SKILL.md files stay lean; depth lives in
   references loaded on demand.
3. **Minimal duplication** — shared knowledge lives once in `standards/`
   and `references/`; skills link to it.
4. **Verifiable quality** — a validator plus tests plus CI keep the library
   honest as it grows.
5. **Machine-maintained catalog** — no hand-edited index to drift out of
   date.

## Directory layout

```
skills/<domain>/<skill-name>/
├── SKILL.md            # required: spec frontmatter + instructions
├── references/         # optional: deep material, loaded on demand
├── scripts/            # optional: bundled executable code (rare, audited)
└── templates/          # optional: output templates (rare)
```

Eleven domains: `ui-ux`, `frontend`, `security`, `seo`, `geo`, `aeo`,
`accessibility`, `performance`, `testing`, `code-quality`,
`agent-engineering`.

Repo-level directories:

| Directory | Contents |
|-----------|----------|
| `agents/` | agent definitions — role cards that select and coordinate skills |
| `workflows/` | multi-skill execution recipes with phases and gates |
| `standards/` | shared cross-skill standards (9 files) referenced by skills |
| `references/` | shared technical references (5 files): OWASP map, WCAG quick ref, CWV thresholds, spec summary, authoring checklist |
| `templates/` | authoring templates: skill, reference file, agent, workflow, audit report |
| `scripts/` | `validate_skills.py` (validator), `generate_catalog.py` |
| `tests/` | unit tests for the validator + fixtures (valid and intentionally invalid) |
| `evaluations/` | behavioral evaluation system (independent from structural validation): scenarios with real inputs, model adapters, evidence-based Pass/Partial/Fail records (see docs/evaluation.md) |
| `docs/` | architecture (this file), research mapping, attribution, validation guide, behavioral evaluation guide, generated catalog, usage guide |
| `.github/workflows/validate.yml` | CI workflow: validation + tests + catalog freshness on every push/PR (see docs/validation.md) |

## Key design decisions

### D1: Spec-strict frontmatter

The official spec defines exactly six frontmatter fields. We use four
(`name`, `description`, `license`, `metadata`) and keep extensions
(`domain`, `version`, `author`, `tags`, `related`) **inside `metadata` as
string values** — the spec-sanctioned extension mechanism. No proprietary
top-level fields. Consequence: any spec-compliant agent can index this
library without breakage.

### D2: Domain directories with flat skill dirs

`skills/<domain>/<skill>/SKILL.md` keeps 80 skills navigable while the
`name` field stays globally unique (validator-enforced). The catalog groups
by domain from metadata.

### D3: Skills link standards; standards own content

Each skill links only the 2-4 shared standards it genuinely needs
(relative paths like `../../../standards/security-standards.md`). This
keeps skills self-contained for agents that only load SKILL.md, while
avoiding content duplication. The validator enforces that links resolve.

### D4: Body length budget (80-260 lines)

SKILL.md bodies are capped so activation stays cheap. Longer material goes
to `references/*.md` one level deep. The validator flags violations.

### D5: Related-skill graph as strings

`metadata.related` holds comma-separated skill names forming a lightweight
graph for agents choosing complements. The validator will verify these
resolve as skills are linked up.

### D6: One validator, zero heavy dependencies

`scripts/validate_skills.py` uses Python stdlib plus optional PyYAML (with
a built-in minimal YAML fallback for the constrained frontmatter subset).
It checks structure, spec compliance, naming, descriptions, body sections,
links, duplicates, content overlap, placeholders, script safety, docs
presence, and catalog freshness — one command, exit-code driven, CI-ready.

### D7: Generated catalog

`docs/skill-catalog.md` is produced by `generate_catalog.py` from live
frontmatter. Editing it by hand is pointless: the validator regenerates and
compares, flagging drift. Humans maintain skills, machines maintain the
index.

### D8: Ethics embedded in security skills

Every security skill carries an Authorization-and-scope section and the
shared security standards define severity scales, evidence rules, and
prohibited actions. Defensive, authorized practice is the library's stated
boundary — enforced by review and validator conventions.

### D9: Agents and workflows are markdown, not code

Agent role cards and workflow recipes are plain markdown following fixed
templates — portable across runtimes, versionable, and free of proprietary
runtime assumptions.

## Data flow (how an agent uses this library)

```
Discovery:   read docs/skill-catalog.md (or scan skills/*/SKILL.md
             frontmatter name+description)
Activation:  load the chosen skills/<domain>/<skill>/SKILL.md
Execution:   follow Procedure; load standards/references when the
             skill says so; verify with the skill's Verification section
Coordination: agents/ cards select skills; workflows/ recipes order
             multi-skill execution with decision gates
```

## Extension policy

- New skill: follow the authoring checklist, run validator + catalog, add a
  CHANGELOG entry (see CONTRIBUTING.md).
- New domain: add the directory, extend `EXPECTED_DOMAINS` in the
  validator, document in the catalog and README.
- Breaking changes (renames/removals): require a changelog note and, if
  skills are linked by name from outside, a deprecation entry.
