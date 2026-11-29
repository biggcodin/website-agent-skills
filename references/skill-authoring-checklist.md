# Skill Authoring Checklist

Distilled authoring checklist for every skill in this library. Consolidates
official spec requirements (see [spec summary](agent-skills-spec-summary.md)),
official best-practice guidance, and this library's quality bar. The
validator (`scripts/validate_skills.py`) enforces the checkable subset.

## Frontmatter

- [ ] `name` matches the parent directory name exactly; lowercase/hyphen
      rules pass (no consecutive hyphens, no leading/trailing hyphen).
- [ ] `description` states what the skill does AND when to use it, with
      concrete trigger keywords a user would type. 80–1024 characters.
- [ ] `license: MIT` (this library's default for original content).
- [ ] `metadata` uses only string values: `domain`, `version`, `author`,
      `tags`, `related` (comma-separated skill names, may be omitted).
- [ ] No non-spec fields outside `metadata`.

## Body structure

- [ ] Purpose stated in the first paragraph (what + outcome).
- [ ] **When to use** / **When not to use** are explicit and mutually
      distinguishable from neighbor skills.
- [ ] Prerequisites and required inputs listed.
- [ ] Numbered execution procedure with concrete actions (commands, file
      reads, decision points) — not vibes.
- [ ] Decision guidance where branching occurs (thresholds, routing).
- [ ] References to shared standards use relative links one level of
      indirection from SKILL.md (e.g., `../../../standards/security-standards.md`).
- [ ] Verification steps define observable evidence of correctness.
- [ ] Failure handling: what to do when inputs are missing, tools fail, or
      scope is exceeded.
- [ ] Limitations stated honestly.
- [ ] Completion criteria define "done".

## Quality bar

- [ ] An agent could execute this without asking a human for procedure.
- [ ] No filler ("leverage synergies"), no restating general knowledge the
      agent already has.
- [ ] Specific numbers, commands, formats, and thresholds where applicable.
- [ ] ≤ ~200 lines of SKILL.md body; deeper material lives in
      `references/*.md` and is loaded on demand.
- [ ] No duplication of another skill: >70% line overlap will be flagged.
- [ ] All examples are original (no copied upstream content without license
      analysis; see `docs/attribution.md`).

## Supporting files

- [ ] Create `references/`, `scripts/`, `templates/`, `examples/` ONLY when
      they add real value; no placeholder files.
- [ ] Scripts: stdlib-first, argument-checked, no network side effects, no
      secrets, safe to run read-only.
- [ ] Every supporting file is referenced from SKILL.md (no orphans).
