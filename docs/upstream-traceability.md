# Upstream Traceability

Every element of this library that is **adapted from or verified against an
upstream source** is recorded here: what came from where, under which
license and commit, why, and what status the adaptation has. This file is
the review record for the 2026-11-30 alignment mission, which deep-read the
actual files of all 12 mandated sources (not just metadata) and reconciled
this repository with them.

Pair with:

- [source-mapping.md](source-mapping.md) — per-source research findings.
- [attribution.md](attribution.md) — license obligations summary.
- [sources/manifest.json](../sources/manifest.json) — machine-readable
  manifest (source, URL, commit, license, review date) for automated
  upstream freshness checks.

## Adaptation record format

| Field | Meaning |
|---|---|
| Source / upstream path | Repository and file(s) the method comes from |
| Upstream commit | SHA the method was verified at |
| License | Upstream license; determines copy vs re-express |
| Review date | Date the upstream file was actually read |
| Adaptation type | `method-adapted` (re-expressed in our words) or `ported` (code derived with attribution) |
| Reason | Why the change improves the skill (often: behavioral-eval evidence) |
| Status | `current` / `needs-recheck` |

## Adaptations — security domain

| Our file | Source | Upstream path | Upstream commit | License | Review date | Type | Reason | Status |
|---|---|---|---|---|---|---|---|---|
| skills/security/vulnerability-assessment (six-gate FP verification) | trailofbits/skills | plugins/fp-check/skills/fp-check/SKILL.md + references | 149d7b21 | CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed; no text reused) | v3 Fail: unverified confirmations; source has a rigorous FP discipline | current |
| skills/security/vulnerability-assessment (SSVC/EPSS/KEV prioritization) | groundfeel/securityskills | skills/vuln-management/cve-triage/SKILL.md | 70bc259b | MIT | 2026-11-30 | method-adapted | v3 Fail also showed scoring-only prioritization; exploitability-first ordering was missing | current |
| skills/security/threat-modeling (actor table, heatmap, trust-boundary sweep, fail-open flag) | groundfeel/securityskills | skills/appsec/threat-modeling/SKILL.md + threat-actor-profiles.md | 70bc259b | MIT | 2026-11-30 | method-adapted | source encodes expert process our skill lacked | current |
| skills/security/supply-chain-security (measured-not-guessed verdicts) | trailofbits/skills | plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md | 149d7b21 | CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed) | "absent measurement is never a clean verdict" governance | current |
| skills/security/secure-code-review (claim restatement before severity) | trailofbits/skills | plugins/fp-check (step-0 restatement concept) | 149d7b21 | CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed) | severity guesses erode review credibility | current |
| agents/security-auditor.md (context-building dossier phase) | trailofbits/skills | plugins/audit-context-building/skills/audit-context-building/SKILL.md | 149d7b21 | CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed) | separates evidence-building from bug-hunting; prevents severity-first bias | current |
| workflows/security-assessment-remediation.md (fixer classification gates) | groundfeel/securityskills | docs/fixer-policy.md | 70bc259b | MIT | 2026-11-30 | method-adapted | hard gates prevent unsafe auto-fixes | current |
| schemas/security-finding.schema.json | groundfeel/securityskills | schemas/finding.schema.json, docs/normalized-json-output.md | 70bc259b | MIT | 2026-11-30 | method-adapted (restructured JSON schema) | machine-readable finding contract for trackers/CI | current |
| skills/security/agent-security (audit-trail completeness step, rollback-capability step) | groundfeel/securityskills | skills/ai-security/agent-security/SKILL.md steps 5-6 | 70bc259b | MIT | 2026-11-30 | method-adapted | logging and undo verification were absent from the procedure | current |
| skills/security/api-security (OWASP API Security Top 10:2023 mapping, API6/API9/API10 checks, XXE item, per-endpoint OWASP-API column) | groundfeel/securityskills | skills/appsec/api-security/api-top10-checklist.md + SKILL.md | 70bc259b | MIT | 2026-11-30 | method-adapted | API category mapping and API6/API10 coverage were missing | current |

## Adaptations — search-visibility domains (geo/seo/aeo)

| Our file | Source | Upstream path | Upstream commit | License | Review date | Type | Reason | Status |
|---|---|---|---|---|---|---|---|---|
| scripts/citability_scorer.py | zubair-trabzada/geo-seo-claude | scripts/citability_scorer.py | 989cae01 | MIT | 2026-11-30 | ported (stdlib-only rewrite, scoring dimensions faithful) | deterministic before/after citability metric was our biggest geo gap | current |
| skills/geo/geo-monitoring (prompt portfolio, cohorts, diagnostic controls, n-run reporting) | coreyhaines31/marketingskills | skills/ai-seo/references/prompt-portfolio.md | 2bf95edb | MIT | 2026-11-30 | method-adapted | v3 Fail: unstable measurement protocol; source's cohort discipline fixes it | current |
| skills/geo/geo-technical (claim→bot mapping) | AgriciDaniel/claude-seo | skills/seo-geo/SKILL.md, skills/seo-technical/SKILL.md | 5d7d85e | MIT | 2026-11-30 | method-adapted | prevents the classic GPTBot/OAI-SearchBot conflation | current |
| skills/seo/structured-data (feature-support-first + type-status ledger) | AgriciDaniel/claude-seo | skills/seo-schema/SKILL.md + deprecated-types ledger | 5d7d85e | MIT | 2026-11-30 | method-adapted | status-from-ledger beats status-from-memory | current |
| references/core-web-vitals-thresholds.md (anti-hallucination guard, noise floor, LCP decomposition) | AgriciDaniel/claude-seo (guard, subparts); vercel-labs/agent-skills (noise-floor concept, re-expressed) | skills/seo/references/cwv-thresholds.md; lib/gates/cwv-poor.mjs | 5d7d85e / 5a37a63 | MIT / none (re-expressed) | 2026-11-30 | method-adapted | prevents invented CWV facts; stops acting on <50-sample p75 | current |
| skills/crawl-index-management (IndexNow key flow, sitemap content checks, priority/changefreq note) | AgriciDaniel/claude-seo | skills/seo-technical/SKILL.md §9, skills/seo-sitemap/SKILL.md, scripts/indexnow_submit.py | 5d7d85e | MIT | 2026-11-30 | method-adapted | IndexNow coverage was absent library-wide; non-Google fast indexing + Copilot/Bing-index tie-in | current |
| skills/technical-seo (Googlebot 2 MB HTML / 64 MB PDF fetch limits; JS-rendering parity sub-checks; X-Robots-Tag most-restrictive wording) | AgriciDaniel/claude-seo | skills/seo-technical/SKILL.md, scripts/page_checks.py (html-over-2mb) | 5d7d85e | MIT | 2026-11-30 | method-adapted | missing fetch-limit facts and JS-parity checks the source mechanizes | current |
| skills/content-optimization (Who/How/Why test, per-type coverage floors, hidden-text check) | AgriciDaniel/claude-seo | skills/seo-content/SKILL.md, skills/seo/references/quality-gates.md, scripts/parse_html.py | 5d7d85e | MIT | 2026-11-30 | method-adapted | Google's canonical E-E-A-T heuristic and per-type floors were absent | current |
| skills/on-page-seo (OG/Twitter preview tags, og:url=canonical check, URL-length flag, truncation phrasing) | AgriciDaniel/claude-seo | skills/seo-page/SKILL.md technical-elements section | 5d7d85e | MIT | 2026-11-30 | method-adapted | social-preview coverage and honest truncation phrasing were absent | current |
| skills/geo-foundations (business-type detection table, brand-presence inventory, Bing/Brave index-membership check) | zubair-trabzada/geo-seo-claude; coreyhaines31/marketingskills | skills/geo-audit/SKILL.md; skills/ai-seo/SKILL.md | 989cae0 / 2bf95ed | MIT | 2026-11-30 | method-adapted | orchestrator's detection/presence steps were missing; composite score deliberately NOT adopted | current |
| skills/aeo-structured-data + skills/seo/structured-data (FAQPage rich results retired May 7 2026, supersedes 2023 gov/health) | AgriciDaniel/claude-seo | skills/seo/references/schema-types.md ledger lines 50-56 | 5d7d85e | MIT | 2026-11-30 | factual correction | our 2023 gov/health claim was outdated and user-facing (MISALIGNED) | current |
| skills/aeo-content (query fan-out clusters, index-first check, 40-60 no-optimum caveat) | coreyhaines31/marketingskills | skills/ai-seo/SKILL.md (fan-out, index membership), references/content-patterns.md | 2bf95ed | MIT | 2026-11-30 | method-adapted | fan-out and index-prerequisite framing absent | current |

## Adaptations — code-quality/testing/agent-engineering/frontend

| Our file | Source | Upstream path | Upstream commit | License | Review date | Type | Reason | Status |
|---|---|---|---|---|---|---|---|---|
| skills/code-quality/code-review (reviewer contract, per-axis findings, repo-standard-wins, declined-to-judge) | mattpocock/skills | skills/engineering/code-review/SKILL.md | 255351f | MIT | 2026-11-30 | method-adapted | v3 Partial: findings missed because review lacked coverage sweeps + contract | current |
| skills/testing/debugging-methodology (red-loop-first, one-variable experiments, stuck protocol) | mattpocock/skills; obra/superpowers | skills/engineering/diagnosing-bugs/SKILL.md; skills/systematic-debugging/SKILL.md | 255351f / 22f0b46 | MIT | 2026-11-30 | method-adapted | merges the two strongest debugging disciplines | current |
| skills/ui-ux/ui-ux-critique (genericness check / design tells) | anthropics/skills; Leonxlnx/taste-skill | skills/frontend-design/SKILL.md; references/copy-tells.md | e4bb5d9 / 952435f | Apache-2.0 / MIT | 2026-11-30 | method-adapted (calibration lists re-expressed) | anti-generic design detection was absent | current |
| skills/ui-ux/color-systems (dark-mode role coverage, brand preservation, luminance gate) | nextlevelbuilder/ui-ux-pro-max-skill | src/ui-ux-pro-max/scripts/design_system.py | 968fb31 | MIT | 2026-11-30 | method-adapted | fixes dark-mode derivation order | current |
| skills/ui-ux/conversion-design (three-question gate, banned/capped devices, NEED-marker) | coreyhaines31/marketingskills | skills/copywriting/SKILL.md + references/ai-tells.md | 2bf95edb | MIT | 2026-11-30 | method-adapted | copy quality was unchecked | current |
| skills/ui-ux/landing-page-design (conversion honesty, action-name persistence) | Leonxlnx/taste-skill; coreyhaines31/marketingskills | SKILL.md §2/§5; copywriting skill | 952435f / 2bf95edb | MIT | 2026-11-30 | method-adapted | fabricated-proof prevention | current |
| skills/ui-ux/interaction-design (motion contract numbers) | Leonxlnx/taste-skill | references/motion.md + SKILL.md house rules | 952435f | MIT | 2026-11-30 | method-adapted | converts "feels responsive" into numbers | current |
| skills/agent-engineering family (discipline-armor concepts: verification-before-completion, honest degraded results) | obra/superpowers | skills/verification-before-completion/SKILL.md | 22f0b46 | MIT | 2026-11-30 | method-adapted (concepts re-expressed) | informed agent-operation standards from v1; re-verified this mission | current |
| skills/code-quality/dependency-analysis (measured-figures-only scoring, unassessed axis rule) | trailofbits/skills | plugins/supply-chain-risk-auditor/.../SKILL.md | 149d7b21 | CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed) | a 0 from an unmeasured axis manufactured risk data | current |
| skills/code-quality/software-architecture (ADR relevance test, deletion test) | mattpocock/skills | skills/engineering/ADR-FORMAT.md (references/), skills/engineering/codebase-design/SKILL.md | 255351f | MIT | 2026-11-30 | method-adapted | stopped over-producing heavyweight ADRs; sharper cohesion diagnostic | current |
| skills/testing/test-planning (seam placement discipline) | mattpocock/skills | skills/engineering/to-spec/SKILL.md, skills/engineering/tdd/SKILL.md | 255351f | MIT | 2026-11-30 | method-adapted | level allocation never said where through to test | current |
| skills/agent-engineering/agent-evaluation (baseline arm + delta reporting, grader split, judge independence, RUBRIC cross-ref) | anthropics/skills; trailofbits/skills | skills/skill-creator (run_eval.py, aggregate_benchmark.py); plugins/*/evals/ (weighted graders) | e4bb5d9 / 149d7b21 | Apache-2.0 / CC-BY-SA-4.0 | 2026-11-30 | method-adapted (re-expressed) | version-vs-version diffing missed the no-skill baseline; two rubrics had no pointer | current |
| skills/agent-engineering/agent-workflow-design (post-fan-in integration verification, independent per-phase review gate) | obra/superpowers | skills/dispatching-parallel-agents/SKILL.md, skills/subagent-driven-development/SKILL.md | 22f0b46 | MIT | 2026-11-30 | method-adapted | per-part contract checks do not prove composition; self-review is not review | current |
| skills/agent-engineering/prompt-engineering (no-op instruction sweep, description trigger-optimization loop) | mattpocock/skills; anthropics/skills | skills/productivity/writing-for-agents/SKILL.md; skills/skill-creator description optimization | 255351f / e4bb5d9 | MIT / Apache-2.0 | 2026-11-30 | method-adapted | context-cost compression lever and eval-driven trigger validation absent | current |
| skills/agent-engineering/task-planning (vertical tracer-bullet slicing, decision-only proportion check) | mattpocock/skills; obra/superpowers | skills/engineering/to-tickets/SKILL.md; skills/writing-plans/SKILL.md | 255351f / 22f0b46 | MIT | 2026-11-30 | method-adapted | horizontal task lists were not executable plans for a fresh-context worker | current |
| skills/ui-ux/state-management — see frontend (state/actions/meta provider contract, versioned localStorage persistence) | vercel-labs/agent-skills | skills/composition-patterns/rules/state-*.md; skills/react-best-practices/rules/client-localstorage-schema.md | 5a37a63 | MIT (frontmatter-declared) | 2026-11-30 | method-adapted | store-coupled UI and unversioned persistence were uncovered | current |
| skills/performance/rendering-performance (content-visibility alternative, useDeferredValue/useTransition, virtualization threshold bands) | vercel-labs/agent-skills | skills/react-best-practices/rules/rendering-content-visibility.md, rerender-use-deferred-value.md | 5a37a63 | MIT (frontmatter-declared) | 2026-11-30 | method-adapted | CSS-level deferral and React concurrent primitives absent | current |
| skills/performance/asset-optimization (barrel-import elimination row, single-LCP-preload caution) | vercel-labs/agent-skills | skills/react-best-practices/rules/bundle-barrel-imports.md; vercel-optimize image-LCP topic (methods only) | 5a37a63 | MIT / none (re-expressed) | 2026-11-30 | method-adapted | CRITICAL-impact bundle rule and LCP preload caution missing | current |
| skills/ui-ux/dashboard-design (heatmap/waterfall/treemap/choropleth/streaming rows, a11y-fallback + data-volume verification) | nextlevelbuilder/ui-ux-pro-max-skill | data/charts.csv | 968fb31 | MIT | 2026-11-30 | method-adapted (re-expressed rows) | chart coverage was 9 relationships vs source's 25 data types | current |
| skills/ui-ux/responsive-design (touch-action, overscroll-behavior, safe-area in procedure) | nextlevelbuilder/ui-ux-pro-max-skill | data/ux-guidelines.csv responsive/touch rows | 968fb31 | MIT | 2026-11-30 | method-adapted | iOS tap delay, scroll containment, safe-area gaps | current |
| skills/ui-ux/typography-systems (starter pairing table) | nextlevelbuilder/ui-ux-pro-max-skill | data/typography.csv (74 pairings, distilled to 10 archetypes) | 968fb31 | MIT | 2026-11-30 | method-adapted (data distilled, not copied) | pairing method had zero concrete starting points | current |
| skills/ui-ux/dashboard-design, responsive-design, typography-systems clamp table (math correction) | (internal consistency fix, verified arithmetically) | n/a | n/a | n/a | 2026-11-30 | factual correction | clamp rows capped at ~600-670 px contradicting their own 320-1200 rule | current |
| skills/accessibility/accessible-forms (never-block-paste, password autocomplete values, inputmode row) | nextlevelbuilder/ui-ux-pro-max-skill | data/ux-guidelines.csv rows 63, 107 (accessible authentication) | 968fb31 | MIT | 2026-11-30 | method-adapted | paste-blocking breaks password managers and SC 3.3.8 | current |
| skills/accessibility/accessible-components/references/aria-patterns.md (accordion trigger id, menuitem placement) | (internal correctness fix per APG) | n/a | n/a | n/a | 2026-11-30 | factual correction | dangling aria-labelledby idref; button nested inside role=menuitem | current |

## Upstream refresh procedure

To check upstream sources for changes without losing our local work:

1. Re-clone each source at the commit recorded in
   `sources/manifest.json` (`git clone` + `git checkout <sha>`), then
   `git log --oneline <sha>..HEAD` to list upstream changes since review.
2. For each upstream change touching a tracked path, re-read the new
   version and decide: absorb (method still fits, update our file + this
   table's commit and date) or skip (diverges from this library's scope —
   record the skip reason in this table's Status, e.g.
   `needs-recheck: upstream changed X`).
3. Never re-copy text wholesale from CC-BY-SA or unlicensed sources —
   re-express; share-alike obligations are documented in attribution.md.
4. The manifest's `reviewed_commit` fields are the freshness baseline:
   any run of step 1 that finds zero new commits closes the check with no
   edits needed.

## Items deliberately NOT adopted

- taste-skill's bundled photographs (Unsplash/Wikimedia credits attach to
  files, not the MIT code) — direction text only.
- taste-skill's Stop-hook gate implementation (hooks are runner-specific;
  concept noted, not ported).
- vercel-labs/agent-skills unlicensed skills' text (vercel-optimize,
  web-design-guidelines, writing-guidelines, deploy-to-vercel) — methods
  re-expressed only; their four `license: MIT` frontmatter skills were not
  needed for our frontend scope this pass.
- anthropics/skills `doc-coauthoring` (no license file in upstream —
  treated as all-rights-reserved).
- groundfeel's role-based index routing (roles/phases axes) — our catalog
  is metadata-generated; routing tables remain a documented option.
- Trail of Bits eval harness code (CC-BY-SA) — protocol documented for
  future implementation from scratch in evaluations/ if ablation arms are
  added.
- ui-ux-pro-max's BM25 retrieval CLI (search.py + core.py) — exists to
  query their 36 CSV catalogs; our skills are self-contained prose where
  the skill itself is the retrieval unit. A search script would index
  nothing and add maintenance surface (decision recorded 2026-11-30).
- ui-ux-pro-max's full CSV corpora (1,934-row google-fonts.csv, 50 KB
  typography.csv machine columns) — contradicts our prose-skill
  architecture; only the 10-archetype pairing distillation was adopted.
- taste-skill's screen-rhythm law and checker scripts (consistency.mjs,
  copy-lint.mjs, gate.mjs) as code — calibrated to their marketing-site
  system and runner-specific; gate/waiver DISCIPLINE encoded as prose in
  our critique/copy-gate methods instead.
- geo-seo-claude's composite GEO Score (0-100, fixed weights 25/20/20/15/
  10/10) and rating bands — invented upstream weights conflict with our
  evidence-itemized penalty scoring in standards/seo-standards.md; the
  ported citability scorer is the only numeric sub-score we keep.
- geo-seo-claude's brand_scanner.py and llmstxt_generator.py as scripts —
  requests/bs4-dependent; presence checks are manual searches and llms.txt
  authoring is already documented in geo-technical.
- geo-seo-claude's agency business operations (crm_dashboard.py, webapp/,
  geo-prospect, geo-proposal, geo-report-pdf, geo-compare, geo-update) —
  agency workflows, outside a website-agent skill library's scope
  (decision recorded 2026-11-30).
