# stocklevel API reference

Handy reference for the Python API.

## bulk_adjust(sku, delta, warehouse, reason, legacy)

Adjusts stock for a SKU.

| Parameter | Type   | Required | Notes |
|-----------|--------|----------|-------|
| sku       | string | yes      | warehouse SKU |
| delta     | int    | yes      | signed adjustment |
| warehouse | string | yes      | one of main/cold |
| reason    | string | yes      | audit reason, mandatory |
| legacy    | bool   | no       | use legacy rounding |

## parseStockCsv(path)

Parses a stock export CSV. Returns rows.

## See also

Ask in #warehousing for anything not covered here.
