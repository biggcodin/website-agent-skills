# Evaluation record: eval-code-quality-001

- **Scenario**: Code review and refactoring plan for a smell-heavy function
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: none
- **Skills under test**: code-quality/code-review, code-quality/refactoring
- **Executed (UTC)**: 2026-11-29T19:54:50Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 0.90 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: Replace Magic
- [PASS] regex: def process(
- [PASS] regex: Refactor
- [PASS] regex: verif

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| C1 | identified | 1.0 | The `process` function violates the Single Responsibility Principle by handling multiple concerns: calculating order totals, applying discounts, formatting output, writing to file, and creating backups. |
| C2 | identified | 1.0 | The code contains magic numbers (0.25, 0.1, 5) without explanation, making it difficult to understand their business meaning and maintain them if business rules change. |
| C3 | partial | 0.5 | The code repeatedly uses pairs of values (order ID and total amount) in different contexts without a proper data structure to represent them. |
| C4 | identified | 1.0 | The function is responsible for file operations that could be handled by a dedicated utility or service. |
| C5 | identified | 1.0 | Create an `Order` class to represent order data. Replace list indices with named attributes. Signature: `class Order: def __init__(self, id, quantity, price, customer_type)` |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | 1. **Replace Magic Number with Named Constant** 2. **Extract Function: calculate_order_total** 3. **Extract Function: format_order_output** 4. **Extract Function: write_backup_file** 5. **Extract Function: process_orders** 6. **Introduce Parameter Object** |
| Q2 | identified | 1.0 | Signature: `def calculate_order_total(quantity, price, customer_type):` Signature: `def format_order_output(order_id, total, is_vip):` Signature: `def write_backup_file(orders, file_path):` Signature: `def process_orders(orders, output_file):` |
| Q3 | identified | 1.0 | ## Findings ## Refactoring plan ## Risks and verification |
| Q4 | identified | 1.0 | 1. **Characterization tests**: Before refactoring, create tests that capture the current behavior by running the function with sample inputs and verifying outputs. 2. **Step-by-step verification**: After each refactoring step, run the tests to ensure no behavior change. |

## Rationale

- Anchors only partially addressed: C3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
