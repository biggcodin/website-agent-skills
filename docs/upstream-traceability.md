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

## Adaptations — search-visibility domains (geo/seo/aeo)

| Our file | Source | Upstream path | Upstream commit | License | Review date | Type | Reason | Status |
|---|---|---|---|---|---|---|---|---|
| scripts/citability_scorer.py | zubair-trabzada/geo-seo-claude | scripts/citability_scorer.py | 989cae01 | MIT | 2026-11-30 | ported (stdlib-only rewrite, scoring dimensions faithful) | deterministic before/after citability metric was our biggest geo gap | current |
| skills/geo/geo-monitoring (prompt portfolio, cohorts, diagnostic controls, n-run reporting) | coreyhaines31/marketingskills | skills/ai-seo/references/prompt-portfolio.md | 2bf95edb | MIT | 2026-11-30 | method-adapted | v3 Fail: unstable measurement protocol; source's cohort discipline fixes it | current |
| skills/geo/geo-technical (claim→bot mapping) | AgriciDaniel/claude-seo | skills/seo-geo/SKILL.md, skills/seo-technical/SKILL.md | 5d7d85e | MIT | 2026-11-30 | method-adapted | prevents the classic GPTBot/OAI-SearchBot conflation | current |
| skills/seo/structured-data (feature-support-first + type-status ledger) | AgriciDaniel/claude-seo | skills/seo-schema/SKILL.md + deprecated-types ledger | 5d7d85e | MIT | 2026-11-30 | method-adapted | status-from-ledger beats status-from-memory | current |
| references/core-web-vitals-thresholds.md (anti-hallucination guard, noise floor, LCP decomposition) | AgriciDaniel/claude-seo (guard, subparts); vercel-labs/agent-skills (noise-floor concept, re-expressed) | skills/seo/references/cwv-thresholds.md; lib/gates/cwv-poor.mjs | 5d7d85e / 5a37a63 | MIT / none (re-expressed) | 2026-11-30 | method-adapted | prevents invented CWV facts; stops acting on <50-sample p75 | current |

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
