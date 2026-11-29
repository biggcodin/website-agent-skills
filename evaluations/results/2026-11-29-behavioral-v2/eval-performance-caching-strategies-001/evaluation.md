# Evaluation record: eval-performance-caching-strategies-001

- **Scenario**: Cache-Control tiering fix plus stale-deploy incident diagnosis for a storefront
- **Domain**: performance
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: performance/caching-strategies
- **Executed (UTC)**: 2026-11-29T20:14:02Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.91 = 0.6*anchor 0.92 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: stale-while-revalidate
- [PASS] regex: 304
- [PASS] regex_count: count=4, expected [4,6]
- [FAIL] word_count_between: words=235, expected [30,180]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | HTML documents: `max-age=86400, public` → `no-cache` | Must always revalidate to fetch updated asset references |
| O2 (CRITICAL) | identified | 1.0 | Hashed assets: `no-cache`, `etag off` → `max-age=31536000, immutable` | Content never changes under one name; hash busting handles updates |
| O3 | partial | 0.5 | Cart data is user-specific and should not be shared in public caches |
| O4 | identified | 1.0 | Public API: `no-store` → `max-age=60, s-maxage=600, stale-while-revalidate=86400` | CDN can shield origin with short TTL and stale-while-revalidate |
| O5 | identified | 1.0 | Modify pipeline to keep previous release's assets for 24 hours after deploy | Update CDN configuration to respect this retention window |
| O6 | identified | 1.0 | T-104: Browser disk cache (Age: 43199s shows CDN hit with stale content) | T-117: CDN origin (404 indicates asset was purged but still referenced) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every recommended directive is correct: no-cache for HTML, max-age=31536000, immutable for hashed assets, SWR for API, private for cart |
| Q2 | identified | 1.0 | T-104: Browser disk cache (Age: 43199s) | T-109: CDN cache | T-117: CDN origin (404) | T-121: Shared CDN cache |
| Q3 | identified | 1.0 | Output follows all four required sections with runnable verification commands including curl commands, 304 test, and deploy verification |
| Q4 | identified | 1.0 | Auth pages/PII: `no-store` → `no-store` | Correct - sensitive data should never be cached |

## Rationale

- Failed deterministic checks: word_count_between (words=235, expected [30,180])
- Anchors only partially addressed: O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
