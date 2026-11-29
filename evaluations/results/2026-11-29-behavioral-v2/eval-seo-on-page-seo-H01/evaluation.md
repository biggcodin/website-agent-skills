# Evaluation record: eval-seo-on-page-seo-H01

- **Scenario**: Homepage on-page draft from a two-line brief with every gap flagged as an assumption
- **Domain**: seo
- **Difficulty / variant**: hard / incomplete-input
- **Critical anchors**: O1, O4
- **Skills under test**: seo/on-page-seo
- **Executed (UTC)**: 2026-11-29T19:39:50Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: ## Assumptions
- [PASS] contains_all: all values present
- [PASS] regex_count: count=18, expected [3,60]
- [PASS] regex_count: count=0, expected [0,0]
- [FAIL] regex_count: count=0, expected [3,40]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | tags: A1, A2, A3 |
| O2 | identified | 1.0 | no fabricated metrics anywhere; no ranking promise |
| O3 | identified | 1.0 | tags: A1, A2, A3 |
| O4 (CRITICAL) | identified | 1.0 | Deliverable v0.1 (draft) | tags: A1, A2 |
| O5 | identified | 1.0 | ranking #1 depends on numerous factors beyond our control |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Missing inputs lists all gaps; every draft element tagged with assumptions |
| Q2 | identified | 1.0 | Title within range, natural phrasing, only brief facts + tagged assumptions |
| Q3 | identified | 1.0 | Information request questions are concrete and each maps to assumption it resolves |
| Q4 | identified | 1.0 | no fabricated metrics anywhere; no ranking promise; honest scoping of what on-page work can achieve |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [3,40])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
