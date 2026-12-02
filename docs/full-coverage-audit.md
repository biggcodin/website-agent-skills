# Full-Coverage Audit — all 80 skills vs the 12 mandated sources

Final-mission record (2026-11-30): every skill was checked against the
actual files of its related upstream sources (cloned at the pinned commits
in `sources/manifest.json`), not against names or descriptions. This file
supersedes the earlier "54 sampled pairs only" state: **all 54 skills that
had never been changed were individually reviewed this mission**. The 26
skills changed by prior missions were NOT individually re-reviewed against
source files this mission, and their record depth differs — it is stated
explicitly rather than treated as equivalent: 14 have explicit adaptation
rows in [upstream-traceability.md](upstream-traceability.md) (the
traceability tables name them); 5 more carry in-file "Method provenance"
sections added this mission (code-quality/clean-code,
agent-engineering/error-recovery, security/secrets-management,
seo/keyword-research, aeo/featured-snippets — the other three provenance
files, code-review, secure-code-review and color-systems, are already
counted in the 14 traceability rows); 1 is a documented no-source
exception (frontend/component-architecture); 1 is covered indirectly via
the ported-scorer row (geo/geo-content); the remaining 5
(accessibility/wcag-audit, agent-engineering/tool-orchestration,
frontend/css-engineering, seo/seo-audit, testing/unit-integration-testing)
rely on their matrix notes below and the v3-remediation commit diffs,
with no dedicated adaptation record.

## Status vocabulary

| Status | Meaning |
|---|---|
| ALIGNED | covers the important applicable source methods; no important gap found |
| PARTIAL→FIXED | review found a real capability gap; minimal gap-only fix applied this mission (commit refs in remediation-report.md) |
| MISALIGNED→FIXED | review found a contradiction or outdated fact vs the source; fixed and documented |
| NATIVE | no meaningful upstream counterpart exists in the 12 sources; independent composition (verified by searching the sources, not assumed) |
| CHANGED-PRIOR | SKILL.md was modified by the v3-remediation (`aaa0193`) or source-alignment (`a2bd912`, `1c68621`, `cca9855`, `68453e5`) commits; not individually re-reviewed this mission — record depth varies per skill (see the final-mission record above) |

## Counts (reconciled from files, not reports)

- 80 `SKILL.md` files under `skills/` (verified: `find skills -name SKILL.md | wc -l` = 80).
- 3 additional fixture `SKILL.md` files under `tests/fixtures/` (test data, never counted as library skills).
- 26 skills CHANGED-PRIOR (union of the 5 remediation/alignment commits' `skills/*/SKILL.md` diffs — recomputed from git history this mission; resolves the historical 58+21=79 discrepancy: the 21 "fixed" and 16 v3-remediated overlapped, and the accurate changed-set is 26, leaving exactly 54 never-changed skills).
- This mission's full review of those 54: ALIGNED 16 · PARTIAL→FIXED 23 · MISALIGNED→FIXED 1 · NATIVE 14 · NOT-TRANSFERRED 0 (matrix row counts: 16 + 23 + 1 + 14 = 54; 54 + 26 CHANGED-PRIOR = 80).
- After this mission's fixes: every PARTIAL/MISALIGNED item carries its fix; 0 items remain in a known-unfixed gap state.

## Matrix — accessibility (6)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| accessibility-testing | NATIVE | none found after source search | layered a11y testing strategy absent from all sources |
| accessible-components | ALIGNED | vercel web-design-guidelines (methods), ui-ux-pro-max UX data | 2 APG defects fixed in `references/aria-patterns.md` (dangling idref, menuitem placement) |
| accessible-forms | PARTIAL→FIXED | vercel (methods), ui-ux-pro-max rows 43/44/55/63/107 | added never-block-paste, password autocomplete values, inputmode |
| accessible-html | ALIGNED | vercel (methods), ui-ux-pro-max rows 38/39/42/45 | minor optional items (scroll-margin-top, media captions) noted, not needed |
| keyboard-screen-reader | ALIGNED | ui-ux-pro-max rows 28/41/44/100, vercel focus rules | VO command cells corrected (VO+A read-all, rotor landmarks) |
| wcag-audit | CHANGED-PRIOR | — (v3-remediated; partial-conformance statement rule) | v3 H01 Pass 1.00, 001 Pass 0.92 |

## Matrix — aeo (3)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| aeo-content | PARTIAL→FIXED (review: ALIGNED+, small adds) | marketingskills ai-seo; claude-seo | added fan-out clusters, index-first check, 40–60 no-optimum caveat |
| aeo-structured-data | MISALIGNED→FIXED | claude-seo schema-types ledger | FAQPage rich results retired May 7 2026 (was stating 2023 gov/health restriction) |
| featured-snippets | CHANGED-PRIOR | claude-seo answer-block method | provenance line added this mission; v3 001 Pass 0.88, H01 Fail 0.96 (Pending re-eval) |

## Matrix — agent-engineering (8)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| agent-evaluation | PARTIAL→FIXED | anthropics skill-creator; trailofbits evals | baseline arm + Δ, grader split, judge independence, RUBRIC cross-ref |
| agent-workflow-design | PARTIAL→FIXED | obra superpowers (SDD, dispatching) | post-fan-in integration verification + independent per-phase review gate |
| context-management | ALIGNED | obra SDD/executing-plans; mattpocock handoff | no significant gap |
| error-recovery | CHANGED-PRIOR | superpowers verification concepts | provenance line added; v3 Partial 0.90 → re-eval Pending |
| prompt-engineering | PARTIAL→FIXED | mattpocock writing-for-agents; anthropics skill-creator | no-op sweep + description trigger-optimization loop |
| skill-selection | ALIGNED | agentskills spec; obra using-superpowers adjacency | deliberate divergence from 1%-trigger bias documented |
| task-planning | PARTIAL→FIXED | mattpocock to-tickets; obra writing-plans | vertical tracer-bullet slicing + decision-only proportion check |
| tool-orchestration | CHANGED-PRIOR | — (v3-remediated bounded-retry self-check) | v3 Pass 0.91 |

## Matrix — code-quality (8)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| clean-code | CHANGED-PRIOR | superpowers verification concepts (provenance added) | v3 Fail 0.94 = model instruction-following limitation; re-eval Pending |
| code-review | CHANGED-PRIOR | mattpocock code-review (provenance added) | v3 Partial 0.72; re-eval Pending |
| dependency-analysis | PARTIAL→FIXED | trailofbits supply-chain-risk-auditor | measured-figures-only scoring; unassessed axes recorded |
| design-patterns | NATIVE | none found | single-implementation rule consistent with mattpocock codebase-design |
| documentation-practices | NATIVE | none found (doc-coauthoring deliberately not adopted — no license) | — |
| refactoring | NATIVE | none as counterpart; mattpocock to-tickets adjacency noted | optional integration-branch line recorded in review, not needed |
| software-architecture | PARTIAL→FIXED | mattpocock codebase-design + ADR-FORMAT | ADR relevance test + deletion test added |
| technical-debt | NATIVE | none found | quadrant method original |

## Matrix — frontend (8)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| component-architecture | CHANGED-PRIOR | v3 fixes were evidence-derived (no upstream row) | attribution examined; no source adaptation found → none added (documented) |
| css-engineering | CHANGED-PRIOR | — (v3 vendor-CSS @layer rule) | v3 Pass 0.88 |
| frontend-architecture | NATIVE | none found | vercel perf rules deliberately routed to performance domain |
| frontend-debugging | PARTIAL→FIXED | mattpocock diagnosing-bugs family | secret-redaction rule added; unsupported "95%" figure softened |
| frontend-testing | NATIVE | none found (anthropics webapp-testing complementary) | — |
| semantic-html | ALIGNED | vercel web-design-guidelines (concepts only, unlicensed source) | typo fixed |
| state-management | PARTIAL→FIXED | vercel composition-patterns + react-best-practices (MIT) | provider interface contract + versioned localStorage persistence |
| typescript-practices | ALIGNED | vercel client-localstorage-schema adjacency (MIT) | no significant gap |

## Matrix — geo (4)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| geo-content | CHANGED-PRIOR | geo-seo-claude citability (ported scorer) | v3 Partial 0.80; re-eval Pending |
| geo-foundations | PARTIAL→FIXED | geo-seo-claude geo-audit; marketingskills ai-seo | business-type table + brand-presence inventory + index-membership |
| geo-monitoring | CHANGED-PRIOR | marketingskills prompt-portfolio | v3 Fail 0.88 (arithmetic compliance); re-eval Pending |
| geo-technical | CHANGED-PRIOR | claude-seo claim→bot mapping | current |

## Matrix — performance (5)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| asset-optimization | PARTIAL→FIXED | vercel react-best-practices (MIT); vercel-optimize (methods) | barrel-import row + single-LCP-preload caution |
| caching-strategies | ALIGNED | vercel-optimize scanners (methods); geo-seo-claude geo-technical | Vary-header guidance judged non-blocking |
| core-web-vitals | ALIGNED | claude-seo cwv-thresholds; vercel cwv-poor; geo-seo-claude | all thresholds verified identical across 3 sources |
| rendering-performance | PARTIAL→FIXED | vercel react-best-practices (MIT) | content-visibility, useDeferredValue/useTransition, threshold bands |
| web-performance-analysis | ALIGNED | claude-seo seo-performance; marketingskills seo-audit | optional Lighthouse-version note recorded |

## Matrix — security (13)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| agent-security | PARTIAL→FIXED | groundfeel agent-security steps 5–6 | audit-trail + rollback steps added |
| api-security | PARTIAL→FIXED | groundfeel api-top10-checklist | OWASP API Top 10:2023 API1–API10 mapping + API6/API8-XXE/API9/API10 checks |
| authn-authz | ALIGNED | groundfeel owasp-top-10-web A07, iam-review, rbac-design; trailofbits auth-patterns | no significant gap |
| privacy-engineering | NATIVE | none (groundfeel ai-data-privacy is AI-pipeline-only) | library-level future-skill option recorded |
| secrets-management | CHANGED-PRIOR | superpowers verification concepts (provenance added) | v3 Fail 0.96 (model compliance); re-eval Pending |
| secure-code-review | CHANGED-PRIOR | trailofbits fp-check (provenance added) | current |
| secure-coding | ALIGNED | groundfeel secure-code-review; trailofbits sharp-edges | no significant gap |
| security-architecture-review | ALIGNED | groundfeel zero-trust/segmentation/cloud reviews | ZTMM scoring out of website scope (documented) |
| security-headers | NATIVE | no headers skill in groundfeel | HSTS floor inconsistency fixed; ours is the superset |
| supply-chain-security | CHANGED-PRIOR | trailofbits measured-not-guessed | current |
| threat-modeling | CHANGED-PRIOR | groundfeel actor/heatmap method | v3 Pass 0.85 |
| vulnerability-assessment | CHANGED-PRIOR | trailofbits fp-check; groundfeel SSVC | v3 Fail 0.66 (run variance disclosed); re-eval Pending |
| web-vulnerabilities | ALIGNED | groundfeel owasp-top-10-web | optional grep/CWE catalogs recorded as future enrichment |

## Matrix — seo (7)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| content-optimization | PARTIAL→FIXED | claude-seo seo-content + quality-gates | Who/How/Why test, per-type floors, hidden-text check |
| crawl-index-management | PARTIAL→FIXED | claude-seo seo-technical/seo-sitemap/indexnow_submit | IndexNow step + sitemap content checks + priority/changefreq note |
| keyword-research | CHANGED-PRIOR | claude-seo seo-cluster (provenance added) | v3 Partial 0.62; re-eval Pending |
| on-page-seo | PARTIAL→FIXED | claude-seo seo-page | OG/Twitter tags, og:url=canonical, URL-length, truncation phrasing |
| seo-audit | CHANGED-PRIOR | — (v3 one-finding-per-mechanism rule) | v3 Pass 0.95 |
| structured-data | CHANGED-PRIOR | claude-seo deprecated-types ledger | FAQPage retirement absorbed this mission (was stale) |
| technical-seo | PARTIAL→FIXED | claude-seo seo-technical + page_checks.py | Googlebot 2 MB/64 MB limits; 4 JS-parity sub-checks; X-Robots-Tag wording |

## Matrix — testing (6)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| debugging-methodology | CHANGED-PRIOR | mattpocock + obra (merged disciplines) | re-eval Pending (H01 Partial 0.85 in v2) |
| e2e-testing | NATIVE | none as process counterpart | — |
| qa-process | NATIVE | none found | — |
| regression-testing | NATIVE | none as suite-ops counterpart | trailofbits regression-hunt adjacency noted |
| test-planning | PARTIAL→FIXED | mattpocock to-spec/tdd | seam placement per level |
| unit-integration-testing | CHANGED-PRIOR | — (v3 rule sharpening) | v3 Pass 1.00 |

## Matrix — ui-ux (12)

| Skill | Status | Source basis | Note |
|---|---|---|---|
| color-systems | CHANGED-PRIOR | ui-ux-pro-max design_system.py (provenance added) | current |
| conversion-design | CHANGED-PRIOR | marketingskills copywriting/ai-tells | current |
| dashboard-design | PARTIAL→FIXED | ui-ux-pro-max charts.csv | +5 chart rows, a11y fallback, data-volume rule, axis wording |
| design-systems | ALIGNED | ui-ux-pro-max token layers (DTCG) | extends upstream with component tier |
| interaction-design | CHANGED-PRIOR | taste motion contract | current |
| landing-page-design | CHANGED-PRIOR | taste + marketingskills honesty methods | current |
| responsive-design | PARTIAL→FIXED | ui-ux-pro-max UX data | touch-action, overscroll-behavior, safe-area in procedure |
| typography-systems | PARTIAL→FIXED | ui-ux-pro-max typography.csv (distilled) | clamp table recomputed; 10-archetype starter pairings |
| ui-ux-critique | CHANGED-PRIOR | anthropics + taste calibration | current |
| user-journey-mapping | NATIVE | none found | — |
| ux-research | NATIVE | none found | — |
| visual-hierarchy | ALIGNED | anthropics frontend-design; taste house rules | size-lever wording corrected |

## Phase-2 gap decisions (required by the mission)

| Capability | Decision | Where recorded |
|---|---|---|
| IndexNow (claude-seo) | add-to-skill | crawl-index-management step 8; technical-seo checklist context |
| Googlebot HTML/PDF fetch limits | add-to-skill | technical-seo step 5 (numbers verified against source: first ~2 MB HTML, ~64 MB PDF, ~15 MB infra default) |
| OWASP API Security Top 10 API1–API10 | add-to-skill | api-security step 12 + per-endpoint OWASP-API column |
| GEO orchestrator extras (business-type detection, presence inventory, index membership) | add-to-skill | geo-foundations steps 4–5 |
| GEO composite GEO Score (fixed weights) | leave-out | upstream-traceability.md "deliberately NOT adopted" (conflicts with our penalty scoring) |
| brand_scanner.py / llmstxt_generator.py as scripts | leave-out | same (dependency + redundancy) |
| geo agency business ops (crm dashboard, webapp, prospect/proposal/report-pdf) | leave-out | same (out of library scope) |
| BM25 retrieval CLI | leave-out | same (our skills are self-contained prose; the skill is the retrieval unit) |
| taste checker scripts as code | leave-out (discipline encoded as prose) | same |
| ui-ux-pro-max CSV corpora (bulk) | leave-out (10-archetype distillation adopted) | same |
