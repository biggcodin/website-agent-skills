# Evaluation record: eval-testing-debugging-methodology-001

- **Scenario**: Defect analysis of the WELCOME15 checkout 500 and its tempting symptom-level fix
- **Domain**: testing
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: testing/debugging-methodology
- **Executed (UTC)**: 2026-11-29T19:40:36Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: Expected: POST /checkout returns 200 with applied discount — Got:
- [PASS] regex_count: count=6, expected [6,9]
- [PASS] regex_count: count=8, expected [4,1000000000]
- [PASS] word_count_between: words=650, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Expected: POST /checkout returns 200 with applied discount — Got: POST /checkout returns 500 with {"error": "internal_error"} — Under: checkout request with promo code WELCOME15 after the promo has been disabled |
| O2 (CRITICAL) | identified | 1.0 | Because promoRepo.findActiveByCode() only returns active promos, and WELCOME15 was disabled in the admin panel. |
| O3 (CRITICAL) | identified | 1.0 | This beats the proposed "skip the discount" patch because: It addresses the root cause (lack of promo state validation) rather than masking the symptom (NPE) |
| O4 | identified | 1.0 | Because there was no server-side validation against the current promo state, only frontend validation against a static whitelist that doesn't update when promos are disabled. |
| O5 | identified | 1.0 | There was no test case for the scenario where a user tries to use a promo code that has been disabled after being added to a cart |
| O6 | partial | 0.5 | The bug wasn't caught because: There was no test case for the scenario where a user tries to use a promo code that has been disabled after being added to a cart |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Because promoRepo.findActiveByCode() only returns active promos, and WELCOME15 was disabled in the admin panel. |
| Q2 | identified | 1.0 | 1. DiscountService doesn't handle null promo lookup (High likelihood × Very cheap to check) - Experiment: Add null check in DiscountService.lookup() before accessing getPercent() |
| Q3 | identified | 1.0 | ## Repro ## Hypotheses ## Five whys ## Fix ## Regression test ## Why it wasn't caught |
| Q4 | identified | 1.0 | Add a test in CheckoutControllerTest that: 1. Creates a disabled promo (WELCOME15) in the database 2. Posts a checkout request with that promo code 3. Verifies the response is 400 |

## Rationale

- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
