# website-agent-skills

A modular, production-quality **AI Agent Skills Library** for website
engineering — 80 original skills across 11 domains, fully compliant with the
official [Agent Skills specification](https://agentskills.io/), plus agent
role definitions, multi-skill workflows, shared standards, a machine-
generated catalog, and a self-validating quality pipeline.

## What's inside

| Domain | Skills | Covers |
|--------|--------|--------|
| ui-ux | 12 | research, journeys, interaction, visual hierarchy, typography, color, design systems, responsive, landing pages, dashboards, conversion, critique |
| frontend | 8 | architecture, components, semantic HTML, CSS, TypeScript, state, debugging, testing |
| security | 13 | threat modeling, secure coding/review, web vulns, API, authn/authz, headers, secrets, supply chain, assessment, privacy, architecture, agent security |
| seo | 7 | technical, on-page, keywords, content, structured data, crawl/index, audit |
| geo | 4 | AI-search foundations, citable content, AI-crawler access, monitoring |
| aeo | 3 | direct answers, featured snippets, answer schema |
| accessibility | 6 | WCAG audit, semantics, keyboard/screen reader, forms, components, testing |
| performance | 5 | analysis, Core Web Vitals, rendering, assets, caching |
| testing | 6 | planning, unit/integration, E2E, regression, debugging, QA process |
| code-quality | 8 | review, refactoring, architecture, clean code, patterns, tech debt, docs, dependencies |
| agent-engineering | 8 | planning, tool orchestration, context, skill selection, workflows, evaluation, error recovery, prompting |

Beyond skills: **8 agents** (`agents/`) — role cards like security auditor,
accessibility auditor, and skill architect; **9 workflows** (`workflows/`)
— recipes like security assessment, SEO audit, and comprehensive
engineering review; **9 standards** (`standards/`); **5 shared references**
(`references/`); **5 authoring templates** (`templates/`).

Full index: [docs/skill-catalog.md](docs/skill-catalog.md) (generated from
skill metadata, never stale).

## Quick start

### For skills-aware agent runtimes

```bash
# copy the domains you need into your agent's skills directory
cp -r skills/security ~/.claude/skills/
cp -r skills/frontend ~/.claude/skills/
```

### For any LLM agent (manual discovery)

1. Read [docs/skill-catalog.md](docs/skill-catalog.md) — name and trigger
   description per skill.
2. Pick the skills matching your task; load their `SKILL.md`.
3. Follow the Procedure; the skill tells you when to load references.

Detailed patterns including orchestrator setups:
[docs/usage.md](docs/usage.md).

## Repository structure

```
├── skills/            80 skills in 11 domains (spec-compliant SKILL.md)
├── agents/            8 agent role cards
├── workflows/         9 multi-skill execution recipes
├── standards/         9 shared standards referenced by skills
├── references/        5 shared technical references
├── templates/         5 authoring templates (skill/agent/workflow/report)
├── scripts/           validate_skills.py + generate_catalog.py
├── tests/             15 unit tests + fixtures for the validator
├── docs/              architecture, research mapping, attribution,
│                      validation guide, usage guide, generated catalog,
│                      installable CI workflow recipe
```

Architecture decisions: [docs/architecture.md](docs/architecture.md).

## Compatibility

Every skill follows the official specification:
frontmatter contains only `name`, `description`, `license`, `metadata`
(with extensions like `domain`/`tags`/`related` kept inside `metadata` as
string values), `name` matches the directory, descriptions are keyword-rich
for reliable triggering, and skill bodies use progressive disclosure
(lean SKILL.md, depth in `references/`). The [spec summary](references/agent-skills-spec-summary.md)
documents the normative rules we enforce.

## Validation

```bash
python3 scripts/validate_skills.py        # full library validation
python3 scripts/generate_catalog.py       # regenerate the catalog
python3 -m unittest discover -s tests -v  # validator test suite
```

The validator checks spec compliance, naming, descriptions, body quality,
links, duplicates, content overlap, script safety, documentation presence,
and catalog freshness. Details: [docs/validation.md](docs/validation.md).
A CI workflow ([.github/workflows/validate.yml](.github/workflows/validate.yml))
runs everything on every push to `main` and every pull request.

## Behavioral evaluation

Structure passing is not the same as working. The
[evaluations/](evaluations/) layer measures how skills **actually perform**:
a real model is given a skill's full SKILL.md plus a concrete task with a
real input artifact (broken markup, vulnerable code, a weak draft...), and
the output is scored as Pass / Partial / Fail with a full evidence record
(verbatim outputs, deterministic format checks, judge verdicts with quotes,
model version, hashes). One scenario per domain (11 total). Run guide and
the committed sample run: [docs/evaluation.md](docs/evaluation.md) and
[evaluations/results/2026-11-29-behavioral-v1/run-summary.md](evaluations/results/2026-11-29-behavioral-v1/run-summary.md).

```bash
make evaluate-list   # list scenarios
make evaluate        # run all (requires the z-ai CLI or another adapter)
```

## Licensing and attribution

This library is **MIT-licensed** and entirely **original content**. Source
repositories were researched for concepts and practices; no text was
copied. The full research record, licensing analysis (including the
deliberate decision to avoid CC-BY-SA content from Trail of Bits to protect
downstream MIT use), and attribution: [docs/source-mapping.md](docs/source-mapping.md)
and [docs/attribution.md](docs/attribution.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md): skill structure requirements,
frontmatter rules, the authoring checklist, validation steps, and the
contribution workflow. Security topics: [SECURITY.md](SECURITY.md).
Changes are tracked in [CHANGELOG.md](CHANGELOG.md).
