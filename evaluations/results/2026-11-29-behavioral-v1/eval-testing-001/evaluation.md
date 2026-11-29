# Evaluation record: eval-testing-001

- **Scenario**: Test plan coverage for a discount function with planted edge cases
- **Domain**: testing
- **Skills under test**: testing/test-planning, testing/unit-integration-testing
- **Executed (UTC)**: 2026-11-29T18:17:51Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: TC-01
- [PASS] regex: boundar
- [PASS] regex_count: count=29, expected [10,40]
- [PASS] regex: Coverage

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| T1 | identified | 1.0 | TC-07: (0.01, "premium", "SAVE10") → 0.01 | TC-08: (10000.00, "standard", "SAVE5") → 8550.00 | TC-14: (0.00, "standard", None) → ValueError | TC-15: (10000.01, "premium", None) → ValueError |
| T2 | identified | 1.0 | TC-01: (10.00, "none", None) | TC-02: (100.00, "standard", None) | TC-03: (200.00, "premium", None) | TC-12: (100.00, "invalid_tier", None) → ValueError |
| T3 | identified | 1.0 | TC-05: (100.00, "premium", "SAVE10") → 85.00 | TC-06: (100.00, "premium", "SAVE5") → 80.00 |
| T4 | identified | 1.0 | TC-13: (50.00, "standard", "INVALID_COUPON") → ValueError |
| T5 | identified | 1.0 | TC-10: (10.50, "standard", "SAVE10") → 8.45 | TC-09: (99.99, "premium", "SAVE10") → 84.99 |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | TC-05: (100.00, "premium", "SAVE10") → 85.00 | TC-06: (100.00, "premium", "SAVE5") → 80.00 |
| Q2 | identified | 1.0 | Test cases are organized by category: Valid case, Boundary case, Edge case, Error case | Coverage rationale includes equivalence partitioning, boundary value analysis, and decision tables |
| Q3 | identified | 1.0 | Required structure: Scope and risks / Test cases / Coverage rationale | Test cases use TC-xx ID format |
| Q4 | identified | 1.0 | No redundant duplicate cases; each case tests a distinct behavior | Cases deliberately left out are justified as out of scope |

## Rationale

