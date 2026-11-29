"""stocklevel — inventory adjustment CLI.

Version history: v2.0 (2025-08) removed the --legacy flag from the adjust
command and renamed parseStockCsv to parse_csv. v2.1 (2025-11) added the
overflow warehouse.
"""

import argparse
import csv


VALID_WAREHOUSES = ("main", "cold", "overflow")


def bulk_adjust(sku: str, delta: int, warehouse: str = "main",
                reason: str = None) -> int:
    """Adjust stock levels."""
    if warehouse not in VALID_WAREHOUSES:
        raise ValueError(f"unknown warehouse: {warehouse}")
    if delta == 0:
        raise ValueError("delta must be non-zero")
    level = load_level(sku, warehouse)
    new_level = level + delta
    if new_level < 0:
        raise ValueError(f"adjustment would take {sku} below zero")
    persist_level(sku, warehouse, new_level)
    audit_log(sku, warehouse, delta, reason)
    return new_level


def parse_csv(path: str) -> list:
    """Parse a stock export CSV into row dicts."""
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def load_level(sku: str, warehouse: str) -> int:
    # reads the current level from the inventory table
    return 0


def persist_level(sku: str, warehouse: str, level: int) -> None:
    # writes the new level back to the inventory table
    ...


def audit_log(sku: str, warehouse: str, delta: int, reason: str) -> None:
    # appends an audit row; reason may be None
    ...


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="stocklevel")
    sub = parser.add_subparsers(dest="cmd", required=True)
    adj = sub.add_parser("adjust")
    adj.add_argument("--sku", required=True)
    adj.add_argument("--delta", type=int, required=True)
    adj.add_argument("--warehouse", default="main")
    adj.add_argument("--reason")
    rep = sub.add_parser("report")
    rep.add_argument("--warehouse", default="main")
    args = parser.parse_args(argv)
    if args.cmd == "adjust":
        print(bulk_adjust(args.sku, args.delta, args.warehouse, args.reason))
    else:
        print(f"report for warehouse {args.warehouse}")
    return 0
