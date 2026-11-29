# Usage Guide

Practical instructions for using this library with an AI agent.

## Who this is for

Any agent runtime that supports the Agent Skills format (folder +
`SKILL.md` with `name`/`description` frontmatter): Claude Code-style CLIs,
IDE agents, custom orchestrators, or any LLM agent you wire yourself.

## Installation patterns

### Pattern A: point your agent at the repo (zero-install discovery)

Most skills-aware runtimes accept a skills directory. Use this repo's
`skills/` directory directly, or copy the domains you need:

```bash
# copy only the domains your project needs
cp -r website-agent-skills/skills/security ~/.claude/skills/
cp -r website-agent-skills/skills/frontend ~/.claude/skills/
```

### Pattern B: manual loading (any LLM agent)

No skills runtime required — an agent prompt can do discovery manually:

1. Read `docs/skill-catalog.md` (name + description per skill).
2. Choose skills relevant to the task (their descriptions state triggers).
3. Load the chosen `skills/<domain>/<skill>/SKILL.md` into context.
4. Follow the skill's Procedure; load linked standards/references only when
   the skill says to.

### Pattern C: build an orchestrator (agents + workflows)

Use `agents/*.md` as role cards (system-prompt modules) and
`workflows/*.md` as execution recipes. A typical orchestration prompt:

> You are the agent described in agents/security-auditor.md. Follow
> standards/agent-operation-standards.md. The task is: <task>. Select and
> execute the skills listed in the agent's skill-selection table.

## Task routing cheat sheet

| You want to... | Start with |
|----------------|-----------|
| Build/fix a web feature | agents/frontend-engineer.md → workflow frontend-build-verify |
| Review a design or UI | agents/ui-ux-design-reviewer.md → workflow ui-ux-design-review |
| Security check (owned systems) | agents/security-auditor.md → workflow security-assessment-remediation |
| Improve search/AI visibility | agents/search-visibility-optimizer.md → workflows technical-seo-audit / geo-aeo-content-optimization |
| Accessibility conformance | agents/accessibility-auditor.md → workflow accessibility-audit-remediation |
| Make the site faster | agents/performance-engineer.md → workflow performance-audit-optimization |
| Test/QA a release | agents/qa-engineer.md |
| Review/refactor code | workflow code-review-refactoring |
| Overall site audit | workflow comprehensive-engineering-review |
| Create/edit skills | agents/skill-architect.md |

## Combining skills safely

- One **primary** skill owns the task; others are auxiliary (see
  skill-selection skill).
- Independent analysis streams can run in parallel with fresh contexts;
  merge per workflow recipes.
- Conflicts resolve by the instruction hierarchy in
  [agent operation standards](../standards/agent-operation-standards.md).

## Security and authorization expectations

Security skills require that you own the target or hold written permission.
The agent should ask when authorization is unclear; if it doesn't, you must
supply the authorization context proactively. See
[SECURITY.md](../SECURITY.md).

## Verification habit

Skills end with Verification and Completion criteria. Make the agent show
evidence (commands run, results observed) before accepting "done" — the
[agent operation standards](../standards/agent-operation-standards.md)
completion checklist exists for this.

## Updating

Pull the repo and re-copy; check [CHANGELOG.md](../CHANGELOG.md) for
breaking changes (skill renames/removals are always recorded there).
