# Evaluation record: eval-seo-seo-audit-001

- **Scenario**: Merge five-track audit notes into one deduplicated scored P0-P2 report
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: seo/seo-audit
- **Executed (UTC)**: 2026-11-29T19:39:53Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.88 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: | # | Severity | Category | Finding | Evidence | Fix |
- [PASS] regex: 1,747
- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['30%', '0.30']
- [PASS] regex: Baseline

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | missed | 0.0 | Row 11: Product template canonical tags pointing to staging domain (technical/crawl)
Row 14: Category template canonical tags pointing to staging domain (technical/crawl)
Row 15: Blog template canonical tags pointing to staging domain (technical/crawl) |
| O2 (CRITICAL) | identified | 1.0 | Row 1: robots.txt returning 503 Service Unavailable on all attempts (technical)
Row 11: Product template canonical tags pointing to staging domain (technical/crawl) |
| O3 | identified | 1.0 | Itemized penalties: critical (503 robots.txt) 25, critical (canonical to staging) 25 × 3 templates = 75
Category score: 100 - (25 + 75) = 0 |
| O4 | identified | 1.0 | P0 (this week)
1. Fix robots.txt returning 503 (critical) - Immediate impact: restore crawlability across the site; estimated 100% crawlability recovery. |
| O5 | identified | 1.0 | Baseline captured on 2025-06-05:
- Site crawlability: 503 error on robots.txt
- Canonical tag issues: 1,747 URLs pointing to staging domain |
| O6 | identified | 1.0 | | # | Check | Source/skill | Alert threshold |
|---|---|---|---|
| 1 | Key URLs return 200 | `curl` loop over top 20 | any 4xx/5xx | |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Row 11: Product template canonical tags pointing to staging domain (technical/crawl)
Row 14: Category template canonical tags pointing to staging domain (technical/crawl) |
| Q2 | identified | 1.0 | | 1 | Critical | Technical | robots.txt returning 503 Service Unavailable on all attempts | Row 1: `curl -sI https://fernwaygear.com/robots.txt` → `HTTP/1.1 503 Service Unavailable` |
| Q3 | identified | 1.0 | Overall Score: 0 + 0 + 22.5 + 18 + 8.7 = 49.2 |
| Q4 | identified | 1.0 | | # | Severity | Category | Finding | Evidence | Fix |
|---|---|---|---|---|---| |

## Rationale

- Critical anchor missed entirely (O1) -> Pass capped to Partial.
- Anchors missed entirely: O1.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
