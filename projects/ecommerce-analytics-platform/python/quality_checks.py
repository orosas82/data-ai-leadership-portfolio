"""Lightweight, dependency-free quality checks for the portfolio order feed."""

from __future__ import annotations

import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path


REQUIRED_COLUMNS = {
    "order_id", "order_date", "paid_date", "delivered_date", "promised_date",
    "order_status", "order_value", "item_count", "channel",
}


def parse_date(value: str) -> date:
    return date.fromisoformat(value)


def validate(path: Path) -> list[str]:
    with path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    issues: list[str] = []
    missing = REQUIRED_COLUMNS - set(rows[0] if rows else [])
    if missing:
        return [f"Missing required columns: {', '.join(sorted(missing))}"]

    identifiers = Counter(row["order_id"] for row in rows)
    duplicates = sorted(key for key, count in identifiers.items() if count > 1)
    if duplicates:
        issues.append(f"Duplicate order IDs: {', '.join(duplicates)}")

    for number, row in enumerate(rows, start=2):
        try:
            order_date = parse_date(row["order_date"])
            delivered_date = parse_date(row["delivered_date"]) if row["delivered_date"] else None
            promised_date = parse_date(row["promised_date"]) if row["promised_date"] else None
            if float(row["order_value"]) < 0:
                issues.append(f"Row {number}: order_value cannot be negative")
            if int(row["item_count"]) < 1:
                issues.append(f"Row {number}: item_count must be at least one")
            if delivered_date and delivered_date < order_date:
                issues.append(f"Row {number}: delivery precedes order date")
            if row["order_status"] == "delivered" and not (delivered_date and promised_date):
                issues.append(f"Row {number}: delivered order needs delivered and promised dates")
        except (ValueError, TypeError) as error:
            issues.append(f"Row {number}: invalid value ({error})")
    return issues


if __name__ == "__main__":
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../data/synthetic_orders.csv")
    findings = validate(input_path)
    if findings:
        print("QUALITY CHECK FAILED")
        print("\n".join(f"- {finding}" for finding in findings))
        raise SystemExit(1)
    print("QUALITY CHECK PASSED: feed is structurally valid.")
