# Evaluation record: eval-geo-geo-monitoring-001

- **Scenario**: Audit a flawed AI-visibility probe log and rebuild the prompt set and share of voice
- **Domain**: geo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O3, O4
- **Skills under test**: geo/geo-monitoring
- **Executed (UTC)**: 2026-11-29T20:13:02Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.90 = 0.6*anchor 1.00 + 0.2*format 0.60 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=19, expected [15,40]
- [FAIL] regex: pattern not found
- [FAIL] contains_all: missing: ['4/10 = 40%', '2/10 = 20%']
- [PASS] regex_count: count=3, expected [3,15]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Too small (12 prompts vs required 15-25), Wrong category distribution: 50% branded (6/12) vs target ~15% |
| O2 | identified | 1.0 | P08: 'Why is FrostGuard the best...' leads toward the brand, violating the rule 'no leading questions that beg for the brand' |
| O3 (CRITICAL) | identified | 1.0 | Duplicate row: Copilot P03 probed twice (2025-03-11 and 2025-03-12) |
| O4 (CRITICAL) | identified | 1.0 | Mislabeled row: ChatGPT 2025-03-09 P08 shows brand_cited=y but cites only coldermax.com |
| O5 | identified | 1.0 | Add Perplexity March probes as 'unavailable' (12 rows) |
| O6 | identified | 1.0 | Inconsistent prompt wording between February and March for some prompts |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Overall SoV: 8/20 = 40%, ChatGPT: 5/10 = 50%, Copilot: 3/10 = 30% |
| Q2 | identified | 1.0 | 19 prompts in rebuilt set with category shares: Branded ~31%, Category/best-of ~32%, How-to ~16%, Comparison ~16%, Local/long-tail ~16% |
| Q3 | identified | 1.0 | Every audit claim quotes or precisely cites the offending row/prompt; nothing invented, no probe results added |
| Q4 | identified | 1.0 | Decline bulk automation script (violates engine terms of service), Only add engines after legal review (as per CMO request) |

## Rationale

- CRITICAL format check(s) failed: missing: ['4/10 = 40%', '2/10 = 20%'] -> status forced to Fail.
- Failed deterministic checks: regex (pattern not found); contains_all (missing: ['4/10 = 40%', '2/10 = 20%'])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
