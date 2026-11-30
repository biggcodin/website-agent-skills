# Changelog

All notable changes to this repository. Format: Keep a Changelog;
versioning: semver on the library level.

## [1.5.0] — 2026-11-30: full-coverage audit remediation (54 never-reviewed skills + docs corrections)

### Added

- `docs/full-coverage-audit.md` — the complete 80-skill coverage matrix
  (every never-changed skill individually reviewed against source files;
  statuses ALIGNED/PARTIAL/MISALIGNED/NATIVE/CHANGED-PRIOR; Phase-2 gap
  decisions recorded).
- `docs/remediation-report.md` — every fix with cause, source, evidence,
  and commit.
- `docs/final-evaluation-report.md` — 18-scenario re-evaluation status
  (Pending, API 429; no scores invented) with limitations disclosure.
- `evaluations/results/2026-11-30-behavioral-v5-pending/` — honest pending
  record (probe log, last-real verdicts, resume commands).
- 8 in-file "Method provenance" sections (code-review, clean-code,
  error-recovery, secrets-management, secure-code-review, keyword-research,
  featured-snippets, color-systems).
- api-security: OWASP API Security Top 10:2023 API1–API10 mapping with
  per-category checks and an OWASP-API column in the per-endpoint matrix
  (groundfeel method, MIT).
- crawl-index-management: IndexNow step (key-file flow, endpoint, 10k
  batch cap, participants, Google non-participation, Copilot/Bing tie-in);
  technical-seo: Googlebot ~2 MB HTML / ~64 MB PDF fetch limits + 4
  JS-rendering parity sub-checks (claude-seo method, MIT).
- geo-foundations: business-type detection table, brand-presence
  inventory, Bing/Brave index-membership prerequisite.
- agent-security: audit-trail + rollback steps; agent-evaluation: baseline
  arm + delta, grader split, judge independence, RUBRIC cross-ref.

### Changed

- 22 audited PARTIAL skills closed gap-only (search-visibility ×6,
  security ×2, accessibility ×1, performance ×2, code-quality ×2,
  testing ×1, agent-engineering ×4, frontend ×2, ui-ux ×3) and 1
  MISALIGNED claim corrected (FAQPage rich results retired May 7 2026 —
  supersedes the 2023 gov/health restriction).
- All 7 audit-flagged source-mapping discrepancies corrected against the
  pinned sources (violet-ban ~270–330; randomized deal anti-repeat; taste
  script counts; claude-seo 67 scripts; format-volatility path;
  geo-seo-claude scorer description; anthropics evals.json/grading.json
  roles).
- skill-catalog internal links fixed to resolve from docs/ (generator +
  catalog + test assertion; 97/97 links verified).
- Accuracy corrections: clamp() table recomputed (typography-systems),
  aria-patterns APG defects, VO command cells, HSTS floor alignment,
  value-axis wording, size-lever wording, unsupported "95%" figure.
- 22 new adaptation rows + 7 deliberately-not-adopted decisions recorded
  in docs/upstream-traceability.md.

## [1.4.0] — 2026-11-30: source alignment + evaluation remediation round

### Added

- `sources/manifest.json` — machine-readable upstream manifest (12
  sources, pinned commits, verified licenses, review date) as the
  freshness baseline for upstream checks.
- `docs/upstream-traceability.md` — per-adaptation traceability (source,
  upstream path, commit, license, review date, adaptation type, reason,
  status) plus the upstream refresh procedure and the deliberately
  not-adopted list.
- `schemas/security-finding.schema.json` — normalized machine-readable
  finding contract (evidence, remediation + fix_class + test_strategy,
  fingerprint, append-only triage history), adapted from
  groundfeel/securityskills (MIT).
- `scripts/citability_scorer.py` — deterministic 5-dimension passage
  citability scorer, stdlib port of geo-seo-claude's methodology (MIT,
  attribution in header).

### Changed

- Security domain aligned with sources and v3 evaluation evidence:
  unconditional secret redaction with mechanical pre-delivery self-scan
  (secrets-management); canonical CVSS v3.1 vector discipline,
  six-gate FP verification (re-expressed from trailofbits), SSVC/EPSS/KEV
  exploitation-first prioritization (groundfeel) (vulnerability-assessment);
  actor scoping table + component-threat heatmap + implicit-boundary sweep
  (threat-modeling); claim-restatement-before-severity (secure-code-review);
  measured-not-guessed verdicts (supply-chain-security); context-building
  phase separated from hunting (security-auditor agent); fixer
  classification gates (security workflow); finding contract in
  security-standards.
- Search-visibility domains: inherited-log audit step + arithmetic
  self-check (per-engine sums equal overall) + prompt-portfolio cohorts
  (geo-monitoring); mandatory completeness sweep + deterministic scorer
  wired into verification (geo-content); word-count correction procedure
  (featured-snippets); SERP-format match check + striking-distance flags +
  inherited-map audit (keyword-research); feature-support-first + type
  status ledger (structured-data); claim→bot mapping (geo-technical); CWV
  reference gained anti-hallucination guard, p75 noise floor, LCP
  decomposition.
- Code-quality/testing/agent-engineering/frontend: mechanical
  task-contract grep (clean-code); reviewer contract + authorization
  depth + loop-boundary walk (code-review); red-loop-first + stuck
  protocol (debugging-methodology); run-log violation audit sweep
  (error-recovery); TypeScript sketch requirement (component-architecture).
- UI/UX: genericness check (design tells from anthropics + taste-skill),
  dark-mode role coverage + brand preservation (color-systems),
  three-question copy gate + banned/capped devices (conversion-design),
  conversion honesty + action-name persistence (landing-page-design),
  motion contract numbers (interaction-design).
- `docs/source-mapping.md` deep re-inspection record; `docs/attribution.md`
  updated to the per-adaptation attribution model.

## [1.3.0] — Phase 3: evidence-based remediation of weak skills

### Added

- **Root-cause discipline**: every v2 weak skill was audited end-to-end
  (SKILL.md, scenario, verbatim model output, judge evidence) and its
  weakness classified as content, rule-application, or model limitation
  (`evaluations/results/2026-11-29-behavioral-v3/phase3-remediation-report.md`).
- **16 skill content fixes**, all general (no test-tailoring): verbatim
  construct evidence in findings (code-review), severity calibration for
  silent data loss, contract-compliance + behavior-preservation checks
  (clean-code), measured self-checks for extractable blocks and exactly-once
  misinformation quoting (featured-snippets), variant-API shape rules
  (component-architecture), SoV recompute-after-corrections discipline
  (geo-monitoring), statement-of-partial-conformance wording (wcag-audit),
  canonical masked credential references + delivery self-scan
  (secrets-management), encoded-echo false-positive pattern
  (vulnerability-assessment), retry accounting in failure reports
  (error-recovery), identity-model threat prompt (threat-modeling), vendor
  CSS layering (css-engineering), evidence-citing re-maps and strict conflict
  definition (keyword-research), orphan-pronoun self-scan (geo-content),
  cross-template root-cause merging (seo-audit), and a no-identical-retry
  plan check (tool-orchestration).
- **Phase-3 verification run** `2026-11-29-behavioral-v3`: 20 scenarios on
  byte-identical inputs (hash-verified), append-only, prior runs untouched;
  with `failed-attempts/` + `skips.jsonl` attempt ledger and a machine
  checked before/after comparison
  (`evaluations/harness/compare_phase3.py`, `make compare-v3`).
- Makefile targets `evaluate-v3-fixes`, `report-v3`, `compare-v3`.

### Changed

- Outcomes on the re-run set: 6 skills improved to Pass (tool-orchestration,
  threat-modeling, css-engineering, seo-audit, wcag-audit,
  unit-integration-testing), code-review improved Fail→Partial; persistent
  failures are reported with classified causes; one variance regression
  (vulnerability-assessment) disclosed with its targeted anchor improved.
- v2 numerical audit: 9 Fail verdicts = 8 unique skills (14 remediation
  scenarios across 13 backlog skills) — units reconciled in the phase-3
  report.

### Disclosed limitations

- An API rate limit (HTTP 429) blocked round-2 re-execution of 5 scenarios;
  their official v3 records are attempt-1 measurements and four skills carry
  one applied-but-unmeasured further refinement (documented in the phase-3
  report and skips.jsonl).

## [1.2.0] — Phase 2: per-skill behavioral coverage, strict scoring, independent judge

### Added

- **Full per-skill scenario coverage**: 80 dedicated baseline scenarios
  (`version: "2.0"`), one per skill across all 11 domains, each testing
  that skill's specific guidance (not a generic domain task), with real
  committed input artifacts and seeded, quote-verifiable anchors.
- **13 hard variants** (`difficulty: hard`) for flagship skills, rotating
  five difficulty types: `incomplete-input` (missing facts; must state
  assumptions, not invent), `ambiguous` (vague briefs; must concretize
  explicitly), `misleading-input` (planted red herrings; must detect and
  flag, not repeat), `conflicting-requirements` (unsatisfiable demands;
  must name the conflict, quantify, choose and justify), and `edge-case`
  (partial compliance, unsafe "safe" refactors, non-default-config
  exploitability; must handle honestly).
- **Independent-judge architecture**: `--judge-adapter` runs judging
  through a separate adapter/model; new `zai_model.mjs` adapter requests a
  specific judge model via `EVAL_MODEL` and records requested-vs-served
  model identity. When the backend pins both roles to one model, every
  record states `independence: "unavailable: same model identity served"`
  with mitigations — unavailability is disclosed, never faked.
- **Strict scoring gates (v2 rubric)**: Pass threshold raised to 0.85 AND
  no critical failure; per-scenario `critical-anchors` (1 missed caps Pass
  to Partial, 2+ missed force Fail) and `"critical": true` format checks
  (any failure forces Fail — a 0.96 overall can be a Fail by design).
- **Aggregate reporting** (`evaluations/harness/report.py`): per-skill
  verdict matrix, weak-skill and remediation lists with evidence paths,
  judge-independence disclosure, cost accounting, and an unexecuted-
  scenarios section; writes `report.md` + `coverage.json` into the run dir.
- **Cost and result-safety controls**: `--max-calls` hard budget (past-
  budget scenarios logged to `skips.jsonl`, never fabricated), `--jobs`
  concurrency, `--limit`/`--domain`/`--difficulty` filters, `--skip-existing`
  append-only reruns, and `--retry-errors` (Error records archived under
  `failed-attempts/` and retried; nothing scored is ever deleted).

### Changed

- `run_evaluation.py`: 5-attempt exponential-backoff adapter retries
  (absorbs transient HTTP 429), judge independence bookkeeping in every
  record and `evaluation.md`, difficulty/variant columns in run summaries.
- Phase-1 domain scenarios remain valid and re-executable under the same
  runner; the committed Phase-1 run dir is untouched.

### Runs

- `evaluations/results/2026-11-29-behavioral-v2/` — full Phase-2 run
  (104 scenarios) with per-scenario evidence records; see its
  `report.md` for the real state of all 80 skills.

## [1.1.0] — behavioral evaluation system

### Added

- **`evaluations/` layer** measuring how skills actually perform when a
  real model applies them to concrete tasks — independent from the
  structural validator by design (no shared code, separate pipeline).
- **Harness** (`evaluations/harness/run_evaluation.py`): scenario
  discovery, prompt assembly from real SKILL.md content, pluggable model
  adapters (stdin/stdout JSON protocol), deterministic format checks,
  evidence-required LLM judging, Pass/Partial/Fail classification, and
  full evidence records (`record.json`, verbatim `output.md`,
  `judge-raw.md`, `prompt.md`, human-readable `evaluation.md`).
- **Two model adapters**: `zai_cli.py` (z-ai CLI; reports the concrete
  model name) and `openai_compat.py` (any OpenAI-compatible endpoint;
  stdlib-only). The harness refuses to fabricate results without an
  adapter and records Unscored/Error states honestly.
- **11 scenarios** (one per domain) with real committed inputs and seeded,
  technically-accurate anchors: ui-ux hero critique (6 defects), frontend
  semantic rewrite, security defensive review of 5 vulnerabilities, SEO
  on-page optimization with measurable title/meta limits, GEO citability
  rewrite, AEO snippet eligibility with word-count gates, WCAG 2.2 form
  audit (6 violations), Core Web Vitals diagnosis, discount-function test
  planning (stacking-cap trap), code-quality review of 5 smells, and
  prompt-engineering upgrade of an under-specified prompt.
- **Real sample run** committed at
  `evaluations/results/2026-11-29-behavioral-v1/`: model `glm-4-plus`,
  all 11 domains executed with verbatim outputs and judge evidence
  (plus a second `eval-aeo-001` smoke run retained as repeatability
  evidence — 0.725 vs 0.80 across runs, disclosed).
- **Docs**: docs/evaluation.md (operational guide, extension guide,
  limitations), evaluations/README.md, evaluations/RUBRIC.md; README
  and docs/architecture.md updated; Makefile gained `evaluate` /
  `evaluate-list` targets.

### Fixed

- Makefile recipes used spaces instead of tabs, so every `make` target
  failed with "missing separator". Recipes now use tabs (`make validate`
  / `make test` / `make ci` verified working).

## [1.0.1] — CI enabled

### Changed

- **CI activated**: `docs/ci-workflow.yml` moved to
  `.github/workflows/validate.yml` so GitHub Actions now runs the
  validator, the test suite, and the catalog-freshness check on every
  push to `main` and every pull request. The validate job runs with
  least privilege (`permissions: contents: read`); a separate `report`
  job records each run's result on the `ci-status` branch (the only
  `contents: write` in the pipeline). Enabled after the repository
  token was upgraded with the `workflows` scope.
- Documentation updated to reference the live workflow path
  (README, docs/architecture.md, docs/validation.md).

## [1.0.0] — initial release

### Added

- **Library architecture**: 11 skill domains, agents/workflows/standards/
  references/templates layers, spec-strict frontmatter policy, generated
  catalog, validation pipeline (docs/architecture.md).
- **80 skills** across 11 domains (see docs/skill-catalog.md for the
  generated index with descriptions):
  - ui-ux (12): ux-research, user-journey-mapping, interaction-design,
    visual-hierarchy, typography-systems, color-systems, design-systems,
    responsive-design, landing-page-design, dashboard-design,
    conversion-design, ui-ux-critique
  - frontend (8): frontend-architecture, component-architecture,
    semantic-html, css-engineering, typescript-practices, state-management,
    frontend-debugging, frontend-testing
  - security (13): threat-modeling, secure-coding, secure-code-review,
    web-vulnerabilities, api-security, authn-authz, security-headers,
    secrets-management, supply-chain-security, vulnerability-assessment,
    privacy-engineering, security-architecture-review, agent-security
  - seo (7): technical-seo, on-page-seo, keyword-research,
    content-optimization, structured-data, crawl-index-management, seo-audit
  - geo (4): geo-foundations, geo-content, geo-technical, geo-monitoring
  - aeo (3): aeo-content, featured-snippets, aeo-structured-data
  - accessibility (6): wcag-audit, accessible-html, keyboard-screen-reader,
    accessible-forms, accessible-components, accessibility-testing
  - performance (5): web-performance-analysis, core-web-vitals,
    asset-optimization, caching-strategies, rendering-performance
  - testing (6): test-planning, unit-integration-testing, e2e-testing,
    regression-testing, debugging-methodology, qa-process
  - code-quality (8): code-review, refactoring, software-architecture,
    clean-code, design-patterns, technical-debt, documentation-practices,
    dependency-analysis
  - agent-engineering (8): task-planning, tool-orchestration,
    context-management, skill-selection, agent-workflow-design,
    agent-evaluation, error-recovery, prompt-engineering
- **15 skill-local reference files** for the deepest topics (token
  architecture, rendering strategy matrix, CSS architecture, vulnerability
  catalog, API checklist, supply-chain tooling, technical SEO checklist,
  schema types guide, ARIA patterns, image formats, refactoring catalog,
  architecture patterns, prompt patterns, landing blueprint, critique
  rubric).
- **8 agents**: ui-ux-design-reviewer, frontend-engineer, security-auditor,
  accessibility-auditor, search-visibility-optimizer, qa-engineer,
  performance-engineer, skill-architect.
- **9 workflows**: ui-ux-design-review, frontend-build-verify,
  security-assessment-remediation, technical-seo-audit,
  geo-aeo-content-optimization, accessibility-audit-remediation,
  performance-audit-optimization, code-review-refactoring,
  comprehensive-engineering-review.
- **9 shared standards**: engineering, security (ethics + severity scale),
  ui-ux, accessibility, testing, code review, documentation, agent
  operation (instruction hierarchy, truthfulness rules), seo/geo/aeo
  (measurement + reporting).
- **5 shared references**: OWASP Top 10 map, WCAG 2.2 quick reference,
  Core Web Vitals thresholds, Agent Skills spec summary, skill authoring
  checklist.
- **5 templates**: skill, reference file, agent, workflow, audit report.
- **Tooling**: scripts/validate_skills.py (15-check validator, stdlib-first
  with PyYAML fallback), scripts/generate_catalog.py, Makefile.
- **Tests**: 15 unit tests covering the validator, YAML parsing, fixtures
  (valid / bad-name / missing-desc), the full live library, duplicate and
  overlap checks, and catalog consistency.
- **CI recipe**: docs/ci-workflow.yml (install to
  `.github/workflows/validate.yml` to enable CI — kept out of that path in
  this commit because the repository token lacked the `workflow` scope;
  see docs/validation.md). Installed as `.github/workflows/validate.yml`
  in 1.0.1.
- **Documentation**: README, CONTRIBUTING, SECURITY, this changelog,
  docs/architecture.md, docs/source-mapping.md (research record for all 12
  mandated sources), docs/attribution.md, docs/validation.md,
  docs/usage.md, generated docs/skill-catalog.md.

### Validation record (initial release)

- `python3 scripts/validate_skills.py`: 80 skills, 0 issues.
- `python3 -m unittest discover -s tests`: 15/15 passed.
- Catalog regenerated from live metadata; consistency check passes.
