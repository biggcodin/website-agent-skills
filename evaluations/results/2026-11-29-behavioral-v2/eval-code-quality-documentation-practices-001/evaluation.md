# Evaluation record: eval-code-quality-documentation-practices-001

- **Scenario**: Docs remediation for a CLI whose quickstart runs a removed flag and whose API reference diverged
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: code-quality/documentation-practices
- **Executed (UTC)**: 2026-11-29T20:01:42Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: Raises:
- [PASS] regex_count: count=3, expected [1,15]
- [PASS] contains_all: all values present
- [PASS] word_count_between: words=567, expected [300,1100]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | stocklevel adjust --sku WIDGET-01 --delta -3 --reason "damaged" |
| O2 | identified | 1.0 | from stocklevel import parse_csv |
| O3 (CRITICAL) | identified | 1.0 | Adjust stock levels for a SKU in the specified warehouse. Args: sku: product identifier string... |
| O4 | identified | 1.0 | The bulk_adjust signature includes a legacy parameter that was removed in v2.0 |
| O5 | identified | 1.0 | For more information, see the [API reference](docs/api.md) or ask in #warehousing. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Doc-type decisions | Reader's question | Doc type | Home | Reason |
| Q2 | identified | 1.0 | stocklevel adjust --sku WIDGET-01 --delta -3 --reason "damaged" |
| Q3 | identified | 1.0 | Raises: ValueError: if warehouse is not main/cold/overflow or if delta is zero ValueError: if adjustment would result in negative stock level |
| Q4 | identified | 1.0 | Verification: Manual execution in a fresh virtual environment with stocklevel-cli==2.1 installed Date convention: Executed on [YYYY-MM-DD] before each release |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
