# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:01:42Z_

---

## Doc-type decisions

| Reader's question | Doc type | Home | Reason |
|------------------|----------|------|--------|
| "What is stocklevel and how do I start?" | README | Repo root | Primary entry point for users |
| "What are all the command options?" | Reference | /docs | More detail than quickstart |
| "What does bulk_adjust accept/return?" | Docstring | In code | Single source of truth for API |
| "How do I run the CLI?" | README | Repo root | Quickstart with actual commands |
| "How do I use the Python API?" | Reference | /docs | Hand-written API reference |

## README fixes

```markdown
# stocklevel

Inventory adjustment CLI for warehouse operators. Adjust stock levels and
produce end-of-day reports for the main, cold and overflow warehouses.

## Install

    pip install stocklevel-cli==2.1

## Quickstart

    stocklevel adjust --sku WIDGET-01 --delta -3 --reason "damaged"
    stocklevel report --warehouse main

## Python API example

    from stocklevel import parse_csv
    rows = parse_csv("day1.csv")
    print(len(rows), "rows imported")

## Commands

### adjust

Adjust stock levels for a SKU.

    stocklevel adjust --sku SKU --delta DELTA [--warehouse WAREHOUSE] [--reason REASON]

### report

Generate a report for a warehouse.

    stocklevel report [--warehouse WAREHOUSE]

## Getting help

For more information, see the [API reference](docs/api.md) or ask in #warehousing.

## Requirements

Python 3.11+.
```

## Docstring rewrite

```python
def bulk_adjust(sku: str, delta: int, warehouse: str = "main",
                reason: str = None) -> int:
    """Adjust stock levels for a SKU in the specified warehouse.

    Args:
        sku: product identifier string (e.g., "WIDGET-01")
        delta: signed integer adjustment (positive for increase, negative for decrease)
        warehouse: one of "main", "cold", or "overflow" (default: "main")
        reason: optional audit trail explanation (recommended for adjustments >5)

    Returns:
        new stock level after adjustment

    Raises:
        ValueError: if warehouse is not main/cold/overflow or if delta is zero
        ValueError: if adjustment would result in negative stock level

    Example:
        >>> bulk_adjust("WIDGET-01", -3, warehouse="main", reason="damaged")
        42
        >>> bulk_adjust("WIDGET-02", 10)
        55
    """
```

## Duplication fix

The `docs/api.md` file will be removed and replaced with a link to the generated API documentation from docstrings. The file contains duplicated and outdated information:

1. The `bulk_adjust` signature includes a `legacy` parameter that was removed in v2.0
2. The `parseStockCsv` function name was renamed to `parse_csv` in v2.0
3. The `warehouse` parameter is marked as required in the API reference but has a default value in the code
4. The `reason` parameter is marked as required in the API reference but is optional in the code

Instead of maintaining this hand-copied reference, users will be directed to the auto-generated documentation from the docstrings, which are the single source of truth.

## Verification plan

1. **Quickstart commands verification**:
   - Command: `stocklevel adjust --sku WIDGET-01 --delta -3 --reason "damaged"`
   - Command: `stocklevel report --warehouse main`
   - Verification: Manual execution in a fresh virtual environment with stocklevel-cli==2.1 installed
   - Date convention: Executed on [YYYY-MM-DD] before each release

2. **Python API example verification**:
   - Command: `from stocklevel import parse_csv; rows = parse_csv("day1.csv")`
   - Verification: Doctest in CI using pytest --doctest-modules
   - CI guard: Added to test suite as test_quickstart_api_example

3. **Docstring examples verification**:
   - Commands: The `>>>` examples in the `bulk_adjust` docstring
   - Verification: Doctest in CI using pytest --doctest-modules
   - CI guard: Added to test suite as test_bulk_adjust_docstring_examples

4. **CLI smoke test**:
   - Command: `stocklevel --help` and `stocklevel adjust --help`
   - Verification: Shell smoke test in CI
   - CI guard: Added to test suite as test_cli_help_available
