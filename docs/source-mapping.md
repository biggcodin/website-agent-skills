# Source Mapping and Research

Research record underlying this library's design. Documented per the
repository's research requirements: what was inspected, what was learned,
what was reused (concepts only), and what was inaccessible. Last researched
at repository creation; **deep re-inspected 2026-11-30** (second pass read
actual skill/reference/script files of all sources — see
[upstream-traceability.md](upstream-traceability.md) for every adaptation
and [../sources/manifest.json](../sources/manifest.json) for the
machine-readable baseline).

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

## Deep re-inspection (2026-11-30) — corrections and additions

A second pass cloned every source at a pinned commit and read actual
files (skills, references, scripts, agents, workflows, CI). Corrections
to the record above, with the verified commit SHAs recorded in
[sources/manifest.json](../sources/manifest.json):

1. **anthropics/skills** @ e4bb5d9: 19 skills + 1 template (not 20 flat);
   per-skill Apache-2.0 LICENSE.txt confirmed; `doc-coauthoring/` ships no
   license — treated as all-rights-reserved. Key methods confirmed by
   file read: eval-driven iteration (`evals/evals.json` DEFINES the evals —
   test prompts plus expectations, per `references/schemas.md`; each run
   directory's `grading.json` RECORDS the graded expectations with
   `text`/`passed`/`evidence` fields, aggregated by
   `scripts/aggregate_benchmark.py`; with-skill vs baseline benchmarking
   via `scripts/run_eval.py`), anti-generic design calibration lists,
   webapp-testing static/dynamic decision tree. (Corrected 2026-11-30
   final mission: evals.json and grading.json had been described with
   conflated roles.)
2. **ui-ux-pro-max** @ 968fb31: 6 SKILL.md + 36 CSV catalogs (~1,900 font
   rows, 23 stack guideline CSVs), pure-stdlib BM25 retrieval CLI with
   score floors and abstention messaging; `design_system.py` resolves
   dark mode via WCAG luminance (<0.18) and derives surfaces around
   preserved brand colors; data-provenance.json carries per-row
   verifiedAt + SLA. `cli/assets/skills/ui-styling/**` is vendored
   Apache-2.0 (noticed this pass).
3. **taste-skill** @ 952435f: single 382-line skill + 22 references +
   10 tool scripts under `scripts/` (start, moments, effects, consistency,
   copy-lint, gate, icons, perf, photos, shoot) plus 10 deal/check `.mjs`
   under `assets/` (20 `.mjs` overall) — consistency checker emits ~179
   FAIL/WARN rule sites; core methods: "deal them, never choose by taste"
   (randomized dealing with cycle-based history anti-repeat — an id returns
   only after every fitting id has been dealt, and the three dealt last stay
   out even across a cycle end; `references/moments.md`), violet-ban
   (OKLCH hue "between about 270 and 330 degrees", `references/system.md`),
   90–95% neutral + one accent ≤3%, screen-rhythm law with 327-site
   evidence, machine-enforced anti-slop copy lint with literal-use
   exceptions, gate/waiver workflow. (Corrected 2026-11-30 final mission:
   earlier record said 11 Node scripts, "deterministic selection",
   275–330 — none matched the source files.)
4. **vercel-labs/agent-skills** @ 5a37a63: 9 skills; NO root license —
   but 4 skills declare `license: MIT` in their SKILL.md frontmatter
   (react-best-practices, composition-patterns, react-native-skills,
   react-view-transitions); those are usable with attribution, the rest
   remain methods-only.
5. **groundfeel/securityskills** @ 70bc259: 50 skills confirmed (45
   domain + 5 roles); index.yaml routing (roles/phases/activities/
   frameworks) cross-validated by Ruby validators; normalized finding
   JSON schema (evidence + remediation + test_strategy + fingerprint),
   fixer-policy with 8 human-review gates; LICENSE reads
   "Copyright (c) 2025 UnitOne.ai".
6. **trailofbits/skills** @ 149d7b2: **99 SKILL.md across 47 plugins**
   (the tree has grown far past the ~30-40 first sampled; 97 real + 2
   fixtures); CC-BY-SA-4.0 confirmed by reading LICENSE (428 lines);
   evals infrastructure verified in-tree (case.yaml schema 1.1, weighted
   regex/llm/file_exists graders, contamination check, ablation
   with/without protocol).
7. **marketingskills** @ 2bf95e: 53 skills confirmed; prompt-portfolio
   methodology (stable-core/exploratory/diagnostic-control cohorts,
   `skills/ai-seo/references/prompt-portfolio.md`) and the
   non-determinism reporting rule — track citation *rate*, e.g. "cited
   in 3 of 5 runs", never a yes/no from one run
   (`skills/ai-seo/references/format-volatility.md` line 88) — read in
   full; AI-tells blacklist with ban/cap semantics and three-question
   copy gate. (Corrected 2026-11-30 final mission: the "cited 3 of 5"
   phrase lives in format-volatility.md, not prompt-portfolio.md.)
8. **claude-seo** @ 5d7d85: 40 SKILL.md (29 core + 11 extension mirrors)
   + **20 agents** + 67 Python scripts (plus 1 `.cjs`) under `scripts/`;
   crawler-claim→bot mapping table
   (OAI-SearchBot governs ChatGPT Search citability, never GPTBot;
   user-triggered fetchers ignore robots.txt), CWV anti-hallucination
   guard, deprecated-schema-types ledger, IndexNow key-flow script.
9. **geo-seo-claude** @ 989cae: 16 skills; citability_scorer.py read in
   full (5 dimensions: answer-block 30 / self-containment 25 / structure
   20 / stats 15 / uniqueness 10; top-5 block average, A–F grades) and
   ported to `scripts/citability_scorer.py` (stdlib-only) under MIT with
   attribution.
10. **obra/superpowers** @ 22f0b4: 15 skills; MIT confirmed; discipline
    armor (Iron Law + Excuse|Reality tables + Red Flags), verification
    Gate Function, systematic-debugging 4 phases + 3-fix architecture
    breaker — verified verbatim in files; concepts re-expressed into our
    testing/agent-engineering skills.
11. **mattpocock/skills** @ 255351: 39 skills; MIT confirmed;
    writing-for-agents levers, feedback-loop-first debugging
    (red-capable command completion criterion), two-axis code review
    with reviewer contract — verified in files; re-expressed into
    code-review and debugging-methodology.
12. **agentskills.io**: spec re-verified (name ≤64 kebab-case must match
    directory, description ≤1024, compatibility ≤500, metadata string
    map, allowed-tools experimental, body <500 lines / ~5k tokens,
    3-level progressive disclosure). No site license found on any
    fetched page — normative citation only.

Outcome of the re-inspection: 8 skills strengthened with source methods
(security ×5 files, search-visibility ×6 files, ui-ux ×4 files,
code-quality/testing/agent-engineering ×4 files), one new deterministic
script (`scripts/citability_scorer.py`), one new schema
(`schemas/security-finding.schema.json`), and this traceability system
(manifest + upstream-traceability). Every adaptation is recorded with
source, path, commit, license, reason, and status in
[upstream-traceability.md](upstream-traceability.md).
