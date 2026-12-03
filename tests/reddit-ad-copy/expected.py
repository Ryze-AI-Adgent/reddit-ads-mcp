#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/. Standard library only.
Run from the repository root: python tests/reddit-ad-copy/expected.py
"""
import csv
import itertools
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "input", "reddit-ads-30d.csv"), newline="", encoding="utf-8")))


def z(x1, n1, x2, n2):
    p = (x1 + x2) / (n1 + n2)
    return (x1 / n1 - x2 / n2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))


def limit(pairs):
    if pairs <= 2:
        return 1.96
    if pairs <= 10:
        return 2.8
    if pairs <= 20:
        return 3.0
    return 3.3


for g in sorted({r["ad_group_id"] for r in ROWS}):
    ads = [r for r in ROWS if r["ad_group_id"] == g]
    clicks = sum(int(r["clicks"]) for r in ads)
    conv = sum(int(r["purchases"]) for r in ads)
    print(f"== {g}: observed purchases per click {conv / clicks:.2%} ==")
    for r in ads:
        i, c, p, s = int(r["impressions"]), int(r["clicks"]), int(r["purchases"]), float(r["spend_usd"])
        print(f"{r['ad_id']}: CTR {c / i:.2%}; purchases per click {p / c:.2%}; "
              f"cost/purchase {s / p:.2f} ({p} on {s:.0f}); len {len(r['headline'])}")
    eligible = [r for r in ads if int(r["impressions"]) >= 1000]
    pairs = list(itertools.combinations(eligible, 2))
    cutoff = limit(len(pairs))
    print(f"CTR: {len(pairs)} pairs, limit |z| >= {cutoff}")
    for a, b in pairs:
        score = z(int(a["clicks"]), int(a["impressions"]), int(b["clicks"]), int(b["impressions"]))
        status = "clears cutoff" if abs(score) >= cutoff else "below cutoff"
        print(f"  {a['ad_id']} vs {b['ad_id']}: z = {score:.2f} -> {status}")
    print("Purchase-rate test skipped because conversion attribution is unknown.")

# sample size for the first test: CTR of the control A1, detect +15% relative
p, d = 1200 / 100000, 0.15
n = 16 * p * (1 - p) / (p * d) ** 2
print(f"Lehr n per variant for CTR p={p:.4f}, d={d}: {n:,.0f} impressions; A1 serves {100000 / 30:,.0f} a day")

HEADLINES = [
    "We spent two years making a keyboard that stays quiet on calls. Ask us anything.",
    "Our quiet keyboard has a 4.8 rating from 2,000 buyers.",
    "How quiet is a mechanical keyboard on a work call?",
    "Quiet mechanical keyboard for home offices. Try it with 60-day returns.",
]
for h in HEADLINES:
    print(f"{len(h):3d} characters: {h}")
