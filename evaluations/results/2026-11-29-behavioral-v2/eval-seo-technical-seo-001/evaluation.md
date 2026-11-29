# Evaluation record: eval-seo-technical-seo-001

- **Scenario**: Post-migration technical audit with noindex header, canonical conflict and redirect chains
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: seo/technical-seo
- **Executed (UTC)**: 2026-11-29T19:40:17Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: | # | Severity | Finding | Evidence | Fix |
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex: Not tested
- [FAIL] contains_any: none present

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | /collections/all page has conflicting indexability signals (X-Robots-Tag: noindex but meta robots: index,follow) |
| O2 (CRITICAL) | identified | 1.0 | Case-variant canonicalization: /Home and /home both return 200 with self-referencing canonical tags |
| O3 | identified | 1.0 | Sale URL redirect chain has 3 hops with an initial 302 instead of 301 |
| O4 | identified | 1.0 | Sitemap lists a 404 URL (/pricing-decimal) and a URL that redirects (/blog/aero-press-guide-2023) |
| O5 | identified | 1.0 | hreflang reciprocity broken: UK page returns no hreflang set, German page references UK with "en-uk" and no x-default |
| O6 | identified | 1.0 | Discontinued product page returns 200 with "no longer exists" message |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Severity ratings match the skill's decision table (noindex/canonical conflicts critical; chains/sitemap/hreflang major; soft-404 minor) |
| Q2 | identified | 1.0 | Every finding cites the exact header, tag, or output line from the pack |
| Q3 | identified | 1.0 | Score arithmetic is exact and itemized (25/10/3 penalties); no invented traffic or indexing numbers |
| Q4 | identified | 1.0 | Fixes are concrete per finding (single 301 target, alignment of every signal, regenerated sitemap, x-default + en-gb) |

## Rationale

- Failed deterministic checks: contains_any (none present)
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
