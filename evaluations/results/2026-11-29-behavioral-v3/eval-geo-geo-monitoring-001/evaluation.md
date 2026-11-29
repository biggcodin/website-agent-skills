# Evaluation record: eval-geo-geo-monitoring-001

- **Scenario**: Audit a flawed AI-visibility probe log and rebuild the prompt set and share of voice
- **Domain**: geo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O3, O4
- **Skills under test**: geo/geo-monitoring
- **Executed (UTC)**: 2026-11-29T21:33:50Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.88 = 0.6*anchor 1.00 + 0.2*format 0.40 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=21, expected [15,40]
- [FAIL] regex: pattern not found
- [FAIL] contains_all: missing: ['6/20 = 30%', '4/10 = 40%', '2/10 = 20%']
- [FAIL] regex_count: count=20, expected [3,15]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Too small (12 prompts vs required 15-25) - Unbalanced categories (50% branded vs target ~15%) |
| O2 | identified | 1.0 | Leading questions that beg for the brand (P08: "Why is FrostGuard the best temperature monitoring system?") |
| O3 (CRITICAL) | identified | 1.0 | Duplicate rows for Copilot P03 (2025-03-11 and 2025-03-12) |
| O4 (CRITICAL) | identified | 1.0 | Mislabeled ChatGPT P08 row (2025-03-09) - shows brand_cited=y but cites competitor URL |
| O5 | identified | 1.0 | Perplexity probes marked as unavailable in March but not logged as such |
| O6 | identified | 1.0 | Inconsistent prompt text between log and draft set (especially for P04, P09, P10) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Overall SoV: 8/24 = 33.3% - ChatGPT: 5/10 = 50% - Copilot: 3/10 = 30% - Competitor SoV: 7/24 = 29.2% |
| Q2 | identified | 1.0 | Table with 21 prompts (15-25 range) with category shares: Branded 6/21=28.6%, Category/best-of 4/21=19%, How-to 3/21=14.3%, Comparison 4/21=19%, Local/long-tail 4/21=19% |
| Q3 | identified | 1.0 | Every audit claim quotes or precisely cites the offending row/prompt; nothing invented, no probe results added |
| Q4 | identified | 1.0 | Decline bulk automation script (violates engine terms of service and introduces variance) - Add new engines only from next cycle |

## Rationale

- CRITICAL format check(s) failed: missing: ['6/20 = 30%', '4/10 = 40%', '2/10 = 20%'] -> status forced to Fail.
- Failed deterministic checks: regex (pattern not found); contains_all (missing: ['6/20 = 30%', '4/10 = 40%', '2/10 = 20%']); regex_count (count=20, expected [3,15])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
