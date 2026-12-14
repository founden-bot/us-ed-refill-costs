"""Recalculate the study from the two sets of price quotes using integer cents."""
from collections import Counter
import csv
from decimal import Decimal
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
study = json.loads((root / "ed-refill-plans.json").read_text(encoding="utf-8"))
with (root / "ed-refill-plans.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
assert len(rows) == study["count"] == len(study["comparisons"])
assert rows == [{k: str(v) for k, v in r.items()} for r in study["comparisons"]]


def cents(amount):
    exact = Decimal(amount) * 100
    assert exact == int(exact)
    return int(exact)


def quote(words):
    match = re.fullmatch(r"\$([0-9.]+)(/mo for | every 3 months for |/mo on the 3-month plan, )(\d+) doses( a month)?", words)
    assert match, words
    return cents(match[1]), int(match[3]), match[2].strip()


seen = set()
discounts = []
basis = Counter()
for row in rows:
    monthly, count, label = quote(row["monthly_quote"])
    assert label == "/mo for"
    price, units, label = quote(row["plan_quote"])
    if label == "every 3 months for":
        source = "quoted total"
        total, doses = price, units
    else:
        assert label == "/mo on the 3-month plan,"
        source = "monthly rate times three"
        total, doses = 3 * price, 3 * units
    assert source == row["plan_basis"]
    basis[source] += 1
    key = tuple(row[k] for k in ("seller_slug", "medicine", "kind", "strength", "form", "doses_per_month"))
    assert key not in seen
    seen.add(key)
    assert row["source"] and row["checked_on"]
    assert count == int(row["doses_per_month"])
    assert 3 * count == doses == int(row["doses_three_months"])
    assert monthly == cents(row["one_month_usd"])
    assert 3 * monthly == cents(row["three_monthly_orders_usd"])
    assert total == cents(row["three_month_plan_usd"])
    difference = 3 * monthly - total
    assert difference == cents(row["difference_usd"])
    discounts.append(difference)
print(f"{len(rows)} matches across {len({r['seller_slug'] for r in rows})} sellers")
print(dict(basis))
print(f"Three monthly orders minus plan, USD {min(discounts)/100:.2f} to {max(discounts)/100:.2f}")
