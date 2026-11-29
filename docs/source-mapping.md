# Source Mapping and Research

Research record underlying this library's design. Documented per the
repository's research requirements: what was inspected, what was learned,
what was reused (concepts only), and what was inaccessible. Last researched
at repository creation.

## Research method

Each source below was inspected through its GitHub metadata, directory tree,
README, and representative skill files (fetched via the GitHub API and raw
file endpoints). Findings below reflect only files actually retrieved;
nothing here is inferred from memory or assumed.

## Sources inspected

### 1. anthropics/skills — https://github.com/anthropics/skills

- **Status**: inspected (repo metadata, full tree, `frontend-design`,
  `skill-creator` SKILL.md files, per-skill LICENSE.txt, THIRD_PARTY_NOTICES.md).
- **Content**: 20 skills (document handling, frontend design, skill-creator,
  webapp-testing, brand, etc.).
- **License**: per-skill Apache-2.0 LICENSE.txt files; third-party notices for
  bundled dependencies.
- **Learned**: opinionated prose guidance style; anti-generic-design
  calibration lists (what generated designs wrongly default to); progressive
  disclosure with references; eval-driven skill iteration (skill-creator).
- **Reuse**: concepts and patterns only. No text copied. Our skills are
  independently written.

### 2. nextlevelbuilder/ui-ux-pro-max-skill — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

- **Status**: inspected (repo metadata, full tree).
- **Content**: 7 UI/UX skills (brand, design, design-system, ui-styling...)
  with CSV-driven design data, deep references, scripts.
- **License**: MIT.
- **Learned**: per-skill reference file organization; design-token reference
  structure (primitive/semantic/component layers); data-driven design
  decision tables.
- **Reuse**: concepts only; independently authored content.

### 3. Leonxlnx/taste-skill — https://github.com/Leonxlnx/taste-skill

- **Status**: inspected (repo metadata, tree).
- **Content**: single "taste" skill for art direction; GitHub Actions
  validation workflow; cross-runtime plugin manifests.
- **License**: MIT.
- **Learned**: CI validation for skills (check-skills.yml) — informed our
  `.github/workflows/validate.yml` and validator design; multi-marketplace
  distribution structure.
- **Reuse**: concept of CI-validated skills; no content reuse.

### 4. vercel-labs/agent-skills — https://github.com/vercel-labs/agent-skills

- **Status**: inspected (repo metadata, tree, `web-design-guidelines`
  SKILL.md).
- **Content**: 9 skills (react-best-practices, composition-patterns,
  web-design-guidelines, deploy-to-vercel...).
- **License**: none found in repo metadata at inspection time — treated as
  **all rights reserved**; therefore zero content reuse.
- **Learned**: pinned-snapshot pattern (upstream rules captured with commit
  SHA + SHA-256); terse `file:line` review output; `metadata` usage for
  version/author/argument-hint.
- **Reuse**: patterns only (pinned references idea noted in our reference
  files' source-of-truth pointers).

### 5. groundfeel/securityskills — https://github.com/groundfeel/securityskills

- **Status**: inspected (repo metadata, tree, index.yaml, threat-modeling
  SKILL.md).
- **Content**: 50 security skills across appsec/cloud/secops/compliance with
  an index.yaml catalog (tags, roles, phases, frameworks, difficulty).
- **License**: MIT.
- **Learned**: catalog-as-data approach; routing tables mapping vulnerability
  classes to skills; strong "When to use" trigger writing.
- **Reuse**: concepts only. Note: their frontmatter uses non-spec fields
  (tags, role, phase, difficulty at top level) — we keep those inside the
  spec-compliant `metadata` map instead.
- **Attribution note**: index.yaml header mentions "unitoneai/security-skills".

### 6. Trail of Bits organization — https://github.com/trailofbits

- **Status**: inspected (organization repository listing, 100 repos;
  detailed tree of `trailofbits/skills`; representative files).
- **Relevant repositories**: `skills` (8488 stars, security research skills,
  **CC-BY-SA-4.0**), `testing-handbook` (CC-BY-4.0), `publications`
  (CC-BY-SA-4.0), `claude-code-config`, `overtly-malicious-skills` (security
  scanner test fixtures, no license), plus tools (manticore, polytracker...).
- **Learned (skills repo)**: eval-driven skill development (evals/ with
  case.yaml + graders); heavy CI validation (loadability checks, interface
  validation); plugin packaging with per-plugin manifests; concept-level
  skills (audit-context-building, variant-analysis, differential-review,
  cvss-scoring) that encode expert process rather than facts.
- **License constraint**: CC-BY-SA-4.0 is share-alike — copying content into
  this MIT repo would force license changes downstream. **Decision: concepts
  and practices only; no textual reuse; no derivative works.** This is the
  reason our security skills are original compositions.
- **Inaccessible**: none; tree and files fetched successfully.

### 7. coreyhaines31/marketingskills — https://github.com/coreyhaines31/marketingskills

- **Status**: inspected (repo metadata, tree).
- **Content**: 53 marketing skills (CRO, copywriting, seo-audit, schema,
  site-architecture, ai-seo...); validate-skills.sh scripts; evals.
- **License**: MIT.
- **Learned**: skill granularity for marketing/CRO; validation script
  conventions; our conversion-design and seo-audit skills incorporate the
  problem space (not the text).
- **Reuse**: concepts only.

### 8. AgriciDaniel/claude-seo — https://github.com/AgriciDaniel/claude-seo

- **Status**: inspected (repo metadata, tree, seo-technical SKILL.md).
- **Content**: 35 SEO skills + 19 sub-agents; deep technical checklists.
- **License**: MIT.
- **Learned**: technical SEO checklist depth (crawl budget, Googlebot fetch
  limits, IndexNow, rendering checks); `argument-hint` style UX; evidence
  labeling per claim. Our technical-seo skill follows a similar
  checklist-driven structure with our own evidence labels ([confirmed] /
  [best practice]).
- **Reuse**: concepts and publicly known technical facts; no text copied.

### 9. zubair-trabzada/geo-seo-claude — https://github.com/zubair-trabzada/geo-seo-claude

- **Status**: inspected (repo metadata, tree, geo-audit SKILL.md).
- **Content**: 16 GEO skills with composite scoring and orchestration.
- **License**: MIT.
- **Learned**: GEO audit decomposition (citability, platform analysis,
  technical, content, schema); composite GEO score presentation; explicit
  citation of the Princeton/Georgia Tech GEO research framing. Our geo
  skills use our own scoring convention from standards/seo-standards.md.
- **Reuse**: concepts only.

### 10. obra/superpowers — https://github.com/obra/superpowers

- **Status**: inspected (repo metadata, tree, writing-skills SKILL.md).
- **Content**: 15 process skills (brainstorming, TDD, systematic-debugging,
  verification-before-completion, writing-skills...).
- **License**: MIT.
- **Learned**: TDD applied to skill authoring (baseline → skill → verify);
  verification-before-completion as a first-class skill; strong
  rationalization-closing technique. Informed our agent-engineering skills
  and agent operation standards.
- **Reuse**: concepts only.

### 11. mattpocock/skills — https://github.com/mattpocock/skills

- **Status**: inspected (repo metadata, tree, engineering/code-review
  SKILL.md).
- **Content**: 39 engineering process skills (code-review, tdd, triage,
  handoff, writing-for-agents...).
- **License**: MIT.
- **Learned**: two-axis review (standards vs spec) with parallel sub-agents;
  smell-baseline approach for undocumented repos; excellent terse procedural
  writing. Informed our code-review skill and agent coordination patterns.
- **Reuse**: concepts only.

### 12. agentskills.io — official Agent Skills specification

- **Status**: inspected (site pages: overview, specification, best
  practices, llms.txt index).
- **Content**: the normative skill format.
- **License**: not stated on pages retrieved — treated as reference
  documentation only; we wrote our own summary in
  [references/agent-skills-spec-summary.md](../references/agent-skills-spec-summary.md)
  with a link to the official source of truth.
- **Learned**: everything normative — frontmatter fields and constraints,
  directory conventions, progressive disclosure, `skills-ref` validation,
  authoring best practices. **This is our primary compatibility standard.**

## Gap analysis (what the sources do not cover well together)

1. **No source covers all 11 domains coherently under the official spec.**
   Security sources use non-spec frontmatter; SEO sources are Claude-specific;
   UI/UX sources lack engineering depth. This library unifies all domains
   under strict spec compliance.
2. **Cross-skill composition** (agents + workflows coordinating skills) is
   present in fragments (superpowers, Trail of Bits, mattpocock) but not as
   a reusable architecture — we made it explicit.
3. **GEO/AEO as separate domains** from SEO is only partially covered
   (geo-seo-claude, ai-seo fragments) — we built a dedicated 7-skill group.
4. **Validation** is script-fragmented across sources — we provide one
   comprehensive stdlib validator with tests and CI.
5. **Catalog drift** — sources maintain catalogs by hand (or not at all);
   we generate ours from skill metadata.

## Inaccessible sources and limitations

- All 12 mandated sources were reachable at inspection time.
- vercel-labs/agent-skills ships no license file (treated as no-reuse).
- agentskills.io license not stated (reference-only usage).
- Individual files inside large trees (e.g., 1665 files in taste-skill,
  758 in ui-ux-pro-max-skill, 1660 in Trail of Bits skills) were sampled via
  representative files rather than exhaustively read; findings describe
  patterns observed across the tree listings plus the sampled files.
