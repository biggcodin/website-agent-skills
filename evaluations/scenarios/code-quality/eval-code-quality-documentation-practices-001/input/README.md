# stocklevel

Inventory adjustment CLI for warehouse operators. Adjust stock levels and
produce end-of-day reports for the main, cold and overflow warehouses.

## Install

    pip install stocklevel-cli==1.4

## Quickstart

    stocklevel adjust --sku WIDGET-01 --delta -3 --legacy
    stocklevel report --warehouse main

## Python API example

    from stocklevel import parseStockCsv
    rows = parseStockCsv("day1.csv")
    print(len(rows), "rows imported")

## Requirements

Python 3.11+.
