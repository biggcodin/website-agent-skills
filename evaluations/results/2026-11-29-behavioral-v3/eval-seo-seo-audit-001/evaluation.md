# Evaluation record: eval-seo-seo-audit-001

- **Scenario**: Merge five-track audit notes into one deduplicated scored P0-P2 report
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: seo/seo-audit
- **Executed (UTC)**: 2026-11-29T21:41:24Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: | # | Severity | Category | Finding | Evidence | Fix |
- [PASS] regex: 1,747
- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['0.30']
- [PASS] regex: Baseline

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Row 11: Product template canonical tag references staging host on 456 URLs<br>Row 14: Category template canonical tag references staging host on 1,203 URLs<br>Row 15: Blog template canonical tag references staging host on 88 URLs |
| O2 (CRITICAL) | identified | 1.0 | Gate check criticals: 1. robots.txt returning 503 Service Unavailable (row 1) 2. Canonical tags pointing to staging domain across product, category, and blog templates (rows 11, 14, 15) |
| O3 | identified | 1.0 | Penalties: critical (503) 25, critical (canonical to staging) 25, major (conflicting noindex) 10 — Score: 100 - (25 + 25 + 10) = 40 |
| O4 | identified | 1.0 | P0 (this week): Fix robots.txt 503 error, Update canonical tags to production domain, Resolve conflicting noindex directives |
| O5 | partial | 0.5 | Baseline metrics: robots.txt returns 200, Canonical tags on all templates point to production domain, Sitemap contains only 200-status URLs |
| O6 | identified | 1.0 | Monitoring checklist: robots.txt returns 200, Canonical tags point to production domain, Sitemap only has 200-status URLs, No staging pages indexed |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Canonical tags on product, category, and blog templates point to staging domain instead of production — Update template code to use production domain in canonical tags across all affected templates (1,747 URLs total) |
| Q2 | identified | 1.0 | Severity: Critical (robots.txt returns 503), Critical (Canonical tags point to staging), Critical (conflicting noindex), Major (broken sitemap), Major (redirect chains) |
| Q3 | identified | 1.0 | Overall (weighted mean): (40 × 0.30) + (60 × 0.15) + (90 × 0.25) + (90 × 0.20) + (87 × 0.10) = 12 + 9 + 22.5 + 18 + 8.7 = 70.2 |
| Q4 | identified | 1.0 | ## Scope and gate check ## Findings ## Scores ## Roadmap ## Measurement plan ## Monitoring checklist |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
