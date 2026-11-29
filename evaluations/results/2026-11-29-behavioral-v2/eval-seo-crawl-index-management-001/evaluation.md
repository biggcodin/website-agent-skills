# Evaluation record: eval-seo-crawl-index-management-001

- **Scenario**: Rebuild index-exclusion policy for a gear shop with a blocked blog and decaying sitemap
- **Domain**: seo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: seo/crawl-index-management
- **Executed (UTC)**: 2026-11-29T20:31:06Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.90 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=57, expected [20,300]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Removed: Disallow: /blog/ | Blog content is valuable for SEO and should be crawled and indexed |
| O2 (CRITICAL) | identified | 1.0 | For /search URLs, the current implementation uses both robots.txt Disallow: /search? AND X-Robots-Tag: noindex |
| O3 (CRITICAL) | identified | 1.0 | https://www.northwindgear.com/old-pricing | 301 redirect to /pricing | Remove from sitemap |
| O4 | identified | 1.0 | The Crawl-delay: 5 directive has been removed from all user-agent groups | Google explicitly ignores it [confirmed] |
| O5 | identified | 1.0 | /guides/daypack-sizing | Add internal links from /guides/daypack-comparison and /guides/backpack-fit-guide |
| O6 | partial | 0.5 | Disallow: /*?filter= | These parameter combinations create infinite URLs with no unique content |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every URL class maps to exactly one mechanism and the Why column cites the skill's rationale |
| Q2 | identified | 1.0 | The corrected robots.txt is syntactically coherent (groups, path prefixes, absolute sitemap URL) |
| Q3 | identified | 1.0 | Sitemap and orphan fixes are specific to the sampled URLs with concrete actions |
| Q4 | missed | 0.0 | no corresponding passage found |

## Rationale

- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
