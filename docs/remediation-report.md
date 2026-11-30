# Remediation Report — 2026-11-30 final mission

Every fix below was applied because a real, documented defect or gap was
found by direct file inspection (54-skill full review + the 7 audit-flagged
documentation discrepancies). Nothing was changed for volume, and no fix
copies source text into MIT-licensed files (method re-expression only;
commit pins preserved). Validation after all fixes:
`python3 scripts/validate_skills.py` = All checks passed (80 skills);
`python3 -m unittest tests.test_validate_skills` = 15/15 OK; all 193+97
internal links resolve; no `SKILL.md` exceeds 500 lines.

## 1. Documentation discrepancies (Phase 3 of the mission) — all 7 verified then fixed

| # | Discrepancy | Source verification | Fix | Commit |
|---|---|---|---|---|
| 1 | violet-ban stated OKLCH 275–330 | `taste-skill/references/system.md:85` says "between about 270 and 330 degrees" | corrected to ~270–330 with source path | 7d04e4d |
| 2 | deal-never-choose described as "deterministic selection" | `references/moments.md` "Deal them, never choose by taste": randomized dealing; history read as cycles; last 3 stay out across cycle end | corrected to randomized deal with cycle-based anti-repeat | 7d04e4d |
| 3 | "11 Node scripts" for taste-skill | `scripts/` = 10 tool scripts; total 20 `.mjs` incl. 10 under `assets/` | corrected to 10 + 10 (20 overall); the "~179 FAIL/WARN rule sites" claim verified accurate (`grep -cE "sev: '(FAIL|WARN)'"` = 179) and kept | 7d04e4d |
| 4 | claude-seo "65 Python scripts" | `scripts/` holds 67 `.py` + 1 `.cjs` | corrected to 67 (+1 .cjs) | 7d04e4d |
| 5 | "cited 3/5, n=5" attributed to prompt-portfolio.md | exact phrase "cited in 3 of 5 runs" is `skills/ai-seo/references/format-volatility.md:88`; cohorts are prompt-portfolio.md | attribution split with both real paths | 7d04e4d |
| 6 | manifest described "4 deterministic scorers" for geo-seo-claude | actual: citability_scorer.py + brand_scanner.py are scorer-type; llmstxt_generator.py is a generator; composite GEO Score is procedural in the geo-audit orchestrator | manifest content_summary corrected | 7d04e4d |
| 7 | anthropics evals roles conflated ("evals.json assertions with text/passed/evidence grading") | `references/schemas.md`: evals.json DEFINES evals (prompts + expectations); run dirs' grading.json RECORDS graded expectations; aggregate_benchmark.py aggregates | roles corrected in source-mapping.md | 7d04e4d |

## 2. In-file attributions added (audit-flagged; genuine derivations only)

| Skill | Attribution added | Why |
|---|---|---|
| code-quality/code-review | mattpocock/skills code-review (MIT, 255351f) | reviewer-contract/per-axis methods genuinely re-expressed (traceability row existed) |
| code-quality/clean-code | obra/superpowers verification-before-completion (MIT) | mechanical-verification discipline genuinely re-expressed |
| agent-engineering/error-recovery | obra/superpowers (MIT) | bounded-retry/verification discipline |
| security/secrets-management | obra/superpowers (MIT) | unconditional-redaction mechanical self-scan discipline |
| security/secure-code-review | trailofbits fp-check (CC-BY-SA-4.0, re-expressed) | claim-restatement method (existing traceability row) |
| seo/keyword-research | claude-seo seo-cluster (MIT, 5d7d85e) | striking-distance routing genuinely from source |
| aeo/featured-snippets | claude-seo (MIT, 5d7d85e) | 40–60-word answer-first block method |
| ui-ux/color-systems | ui-ux-pro-max design_system.py (MIT, 968fb31) | dark-mode luminance-gate derivation |

`frontend/component-architecture` was examined and **no attribution added**:
its fixes were derived from behavioral-evaluation evidence, not from an
upstream source (determination recorded here instead of inventing one).

## 3. Skill fixes from the 54-skill review (search-visibility)

| Skill | Gap closed | Source | Commit |
|---|---|---|---|
| seo/crawl-index-management | IndexNow key-file flow, endpoint, ≤10k batch, 6 participants, Google non-participation, Copilot/Bing tie-in; sitemap content checks (cross-host/dupes/tokens/lastmod/nesting); priority/changefreq note | claude-seo (MIT) | 30360b9 |
| seo/technical-seo | Googlebot ~2 MB HTML / ~64 MB PDF fetch limits; 4 JS-rendering parity sub-checks (canonical conflict, JS noindex survival, non-200 no-render, JS-injected JSON-LD); X-Robots-Tag "most restrictive applies" wording | claude-seo (MIT) | 30360b9 |
| seo/content-optimization | Who/How/Why test; per-type coverage floors; visible-but-hidden-text check | claude-seo (MIT) | 30360b9 |
| seo/on-page-seo | OG/Twitter preview tags + og:url=canonical; URL-length flag; "may be truncated" phrasing rule; external-link guidance | claude-seo (MIT) | 30360b9 |
| seo/structured-data + aeo/aeo-structured-data | FAQPage rich results fully retired May 7 2026 (supersedes 2023 gov/health) — MISALIGNED fix, 3 locations | claude-seo schema-types ledger (MIT) | 30360b9 |
| aeo/aeo-content | query fan-out clusters; index-first check; 40–60-word no-measured-optimum caveat | marketingskills (MIT) | 30360b9 |
| geo/geo-foundations | business-type detection table; brand-presence inventory (YouTube/Reddit/Wikipedia/LinkedIn); Bing/Brave index-membership prerequisite | geo-seo-claude + marketingskills (MIT) | 30360b9 |

## 4. Skill fixes (security)

| Skill | Gap closed | Source | Commit |
|---|---|---|---|
| security/api-security | OWASP API Security Top 10:2023 mapping (API1–API10 table with per-category checks); API6 velocity caps/anti-automation/step-up; API8 XXE (disallow-doctype-decl) + 405; API9 shadow-API diff + debug-endpoint sweep; API10 upstream schema validation/TLS/timeouts; OWASP-API column in per-endpoint matrix; SSRF cross-ref; limitation line updated | groundfeel api-top10-checklist (MIT) | d631129 |
| security/agent-security | audit-trail completeness step; rollback-capability step; report includes both | groundfeel agent-security (MIT) | d631129 |
| security/security-headers | HSTS verification floor aligned with 2-year target (internal contradiction) | internal consistency | d631129 |

## 5. Skill fixes (accessibility + performance)

| Skill | Gap closed | Source | Commit |
|---|---|---|---|
| accessibility/accessible-forms | never-block-paste anti-pattern (SC 3.3.8); current-password/new-password rows; inputmode row | ui-ux-pro-max UX data (MIT) | 021f6d6 |
| accessibility/accessible-components ref | aria-patterns.md: accordion trigger given `id="acc-1-h"` (dangling aria-labelledby fixed); menu items `<li role="none"><button role="menuitem">` per APG | internal correctness | 021f6d6 |
| accessibility/keyboard-screen-reader | VO read-all = VO+A (was VO+B); landmark navigation via rotor | internal correctness | 021f6d6 |
| performance/asset-optimization | barrel-import elimination row (deep imports / optimizePackageImports); "preload exactly one LCP candidate" caution | vercel react-best-practices (MIT) + vercel-optimize (methods) | 021f6d6 |
| performance/rendering-performance | content-visibility:auto + contain-intrinsic-size alternative; useDeferredValue/useTransition; virtualization threshold bands reconciled (500-row window; ~50–100 heavy rows) | vercel react-best-practices (MIT) | 021f6d6 |

## 6. Skill fixes (code-quality / testing / agent-engineering)

| Skill | Gap closed | Source | Commit |
|---|---|---|---|
| code-quality/dependency-analysis | score measured figures only; unassessed axes recorded with reason, never scored 0 | trailofbits supply-chain-risk-auditor (CC-BY-SA, re-expressed) | 81935cb |
| code-quality/software-architecture | ADR relevance test (hard to reverse + surprising + real trade-off; one paragraph allowed); deletion test for cohesion | mattpocock (MIT) | 81935cb |
| testing/test-planning | seam placement per level (public interface / highest existing seam) | mattpocock to-spec/tdd (MIT) | 81935cb |
| agent-engineering/agent-evaluation | baseline arm + Δ reporting; mechanical-vs-judged split; judge independence; cross-ref to evaluations/RUBRIC.md | anthropics skill-creator + trailofbits evals | 81935cb |
| agent-engineering/agent-workflow-design | post-fan-in integrated verification; independent per-phase review gate | obra superpowers (MIT) | 81935cb |
| agent-engineering/prompt-engineering | no-op instruction sweep; description trigger-optimization query set | mattpocock + anthropics | 81935cb |
| agent-engineering/task-planning | vertical tracer-bullet slicing; decision-only proportion check | mattpocock to-tickets + obra writing-plans (MIT) | 81935cb |

## 7. Skill fixes (frontend + ui-ux)

| Skill | Gap closed | Source | Commit |
|---|---|---|---|
| frontend/state-management | state/actions/meta provider decoupling contract; versioned localStorage persistence (prefixed keys, try/catch, written migration) | vercel composition-patterns + react-best-practices (MIT) | 0d320d9 |
| frontend/frontend-debugging | secret-redaction rule for shared repro artifacts; "95%" unsupported figure softened | mattpocock diagnosing-bugs family (MIT) | 0d320d9 |
| ui-ux/dashboard-design | +heatmap/waterfall/treemap/choropleth/streaming chart rows; a11y-fallback verification; SVG-vs-Canvas data-volume rule; "value axis (x-axis)" wording fix | ui-ux-pro-max charts.csv (MIT) | 0d320d9 |
| ui-ux/responsive-design | touch-action: manipulation; overscroll-behavior: contain; safe-area env() moved into procedure | ui-ux-pro-max UX data (MIT) | 0d320d9 |
| ui-ux/typography-systems | clamp table recomputed from its own formula (old rows capped at ~600–670 px; new rows verified to hit min at 320 px and max at 1200 px for every step); 10-archetype starter pairing table | internal math + ui-ux-pro-max typography.csv (MIT, distilled) | 0d320d9 |
| frontend/semantic-html | "-axe-core" typo | internal | 0d320d9 |
| ui-ux/visual-hierarchy | size lever corrected to "≥1.25× font size (≈1.56× area)" (the old area clause was weaker than the font clause and made the rule vacuous) | internal consistency | 0d320d9 |

## 8. Structural fix found by the link check

| Item | Defect | Fix | Commit |
|---|---|---|---|
| docs/skill-catalog.md (97 links) + scripts/validate_skills.py + tests/test_validate_skills.py | catalog linked `skills/...` relative to docs/ — broken since v1 locally and on GitHub | generator emits `../skills/...`, `../agents/...`, `../workflows/...`; catalog regenerated; test assertion updated to the corrected format; 97/97 links verified | 39e32a5 |

## 9. What was deliberately NOT changed

- 17 ALIGNED skills and 14 NATIVE skills: kept unchanged (beyond the small documented accuracy corrections listed above), per mission rule.
- The 7 flagged documentation discrepancies in historical evaluation records (`evaluations/results/*/prompt.md` containing the same "[h"-stripping artifact) were left untouched: those are frozen run inputs/records under the append-only policy.
- No source text was copied; every addition is re-expressed with a provenance tag; commit pins in `sources/manifest.json` preserved.
