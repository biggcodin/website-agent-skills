# Evaluation record: eval-code-quality-001

- **Scenario**: Code review and refactoring plan for a smell-heavy function
- **Domain**: code-quality
- **Skills under test**: code-quality/code-review, code-quality/refactoring
- **Executed (UTC)**: 2026-11-29T18:16:20Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 0.90 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: Extract
- [PASS] regex: def process(
- [PASS] regex: Refactor
- [PASS] regex: test

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| C1 | identified | 1.0 | The function violates the single responsibility principle. It handles discount calculation, VIP processing, output formatting, and file writing - all in one function. |
| C2 | identified | 1.0 | Magic numbers make the code hard to understand and maintain. What does 0.25 represent? Why 100? Why 5? These values are not documented and would require deep understanding to modify. |
| C3 | identified | 1.0 | The code for writing output is duplicated with only a small variation in the message format. |
| C4 | partial | 0.5 | The code uses index-based access to order data (o[0], o[1], o[2], o[3]). This makes the code unclear about what each position represents |
| C5 | identified | 1.0 | The code uses index-based access to order data (o[0], o[1], o[2], o[3]). This makes the code unclear about what each position represents and changes to the order structure would break the code. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | 1. **Extract Function - Calculate Discount**
2. **Replace Magic Number with Named Constant**
3. **Extract Function - Process Order**
4. **Extract Function - Format Output**
5. **Extract Function - Write Backup File**
6. **Extract Function - Process Orders** |
| Q2 | identified | 1.0 | VIP_DISCOUNT = 0.25
STANDARD_DISCOUNT = 0.1
FREE_SHIPPING_THRESHOLD = 100
FREE_SHIPPING_DISCOUNT = 5 |
| Q3 | identified | 1.0 | ## Findings

## Refactoring plan

## Risks and verification |
| Q4 | identified | 1.0 | ### Verification Steps

1. **Characterization Test**: Create a test that captures the exact behavior of the original function with various input cases |

## Rationale

- Anchors only partially addressed: C4.
