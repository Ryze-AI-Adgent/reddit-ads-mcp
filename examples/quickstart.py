from collections import defaultdict
from datetime import date
from decimal import InvalidOperation
from argparse import ArgumentParser
import csv
from decimal import Decimal
from pathlib import Path


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"{path.name}: missing columns or duplicate headers")
        missing = sorted(set(required) - set(reader.fieldnames))
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError(f"{path.name}: no data rows")
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path.name}: rows must have the same columns as the header")
        return rows


def count(value):
    number = int(value)
    if number < 0:
        raise ValueError("counts must be nonnegative")
    return number


def amount(value):
    number = Decimal(value)
    if not number.is_finite() or number < 0:
        raise ValueError("amounts must be finite and nonnegative")
    return number


def summarize(path):
    identity = ("week_start", "week_end", "campaign_id", "ad_group_id", "ad_id", "placement")
    rows = read_rows(path, (*identity, "spend_usd", "click_purchases"))
    groups = defaultdict(list)
    spans = {}
    seen = set()
    for row in rows:
        key = tuple(row[name].strip() for name in identity)
        start, end = map(date.fromisoformat, key[:2])
        if start > end or not all(key) or key in seen:
            raise ValueError("invalid period, blank identifier, or repeated placement row")
        seen.add(key)
        spans.setdefault(key[2:], []).append((start, end))
        purchases = count(row["click_purchases"]) if row["click_purchases"].strip() else None
        groups[key[2], key[-1]].append((amount(row["spend_usd"]), purchases))

    for periods in spans.values():
        periods.sort()
        if any(left[1] >= right[0] for left, right in zip(periods, periods[1:])):
            raise ValueError("overlapping date ranges for the same ad and placement")

    report = ["Campaign | Placement | Spend | Click purchases | Cost per click purchase"]
    for (campaign, placement), metrics in sorted(groups.items()):
        spend = sum(item[0] for item in metrics)
        total = None if any(item[1] is None for item in metrics) else sum(item[1] for item in metrics)
        purchases = "unknown" if total is None else str(total)
        cpa = "unknown" if total is None else f"{spend / total:.2f} USD" if total else "n/a"
        report.append(f"{campaign} | {placement} | {spend:.2f} USD | {purchases} | {cpa}")
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description="Reconcile a normalized Reddit Ads placement export.")
    parser.add_argument("export", type=Path)
    args = parser.parse_args()
    try:
        print("\n".join(summarize(args.export)))
    except (OSError, ValueError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"{error}\n")
