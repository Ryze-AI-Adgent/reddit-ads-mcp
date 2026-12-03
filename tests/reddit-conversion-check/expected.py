#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/. Standard library only.
Run from the repository root: python tests/reddit-conversion-check/expected.py
"""
import csv
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    return list(csv.DictReader(open(os.path.join(HERE, "input", name), newline="")))


orders = {r["date"]: (int(r["orders"]), float(r["revenue_usd"])) for r in load("shop-orders-daily.csv")}
red = {r["date"]: r for r in load("reddit-conversions-daily.csv")}
ga4 = {r["date"]: (int(r["purchases"]), float(r["purchase_revenue_usd"])) for r in load("ga4-purchases-daily.csv")}
spend = load("reddit-adgroup-spend-daily.csv")
days = sorted(orders)

real = sum(o for o, _ in orders.values())
rev = sum(v for _, v in orders.values())
clk = sum(int(red[d]["purchase_click_conversions"]) for d in days)
tot = sum(int(red[d]["purchase_total_conversions"]) for d in days)
val = sum(float(red[d]["purchase_total_value"]) for d in days)
g = sum(p for p, _ in ga4.values())
print(f"period {days[0]} to {days[-1]}: real orders {real}, revenue {rev:.0f}, AOV {rev / real:.2f}")
print(f"Reddit click {clk} R={clk / real:.3f}; total {tot} R={tot / real:.3f}; GA4 {g} R={g / real:.3f}")

avg = real / len(days)
daily_r = {d: int(red[d]["purchase_click_conversions"]) / orders[d][0] for d in days}
breaks = [d for d in days if int(red[d]["purchase_click_conversions"]) == 0
          and orders[d][0] >= 3 and orders[d][0] >= 0.3 * avg and float(red[d]["spend_usd"]) > 0]
base_days = [d for d in days[:14] if d not in breaks]
base = statistics.median(daily_r[d] for d in base_days)
print(f"baseline R (median of first 14 days without breaks, {len(base_days)} days) = {base:.3f}")
for d in breaks:
    print(f"break day {d}: orders {orders[d][0]}, expected Reddit {orders[d][0] * base:.1f}, spend {red[d]['spend_usd']}")
bs = sum(float(red[d]["spend_usd"]) for d in breaks)
bp = sum(float(r["spend_usd"]) for r in spend if r["date"] in breaks and r["optimization_event"] == "Purchase")
print(f"break spend {bs:.0f}, of which Purchase-optimizing ad groups {bp:.0f}")

lim = 1.5 * base
first_single = next(d for d in days if d not in breaks and daily_r[d] > lim and d > breaks[-1])
above = []
for i in range(2, len(days)):
    w = days[i - 2:i + 1]
    r = sum(int(red[d]["purchase_click_conversions"]) for d in w) / sum(orders[d][0] for d in w)
    above.append((days[i], r, r > lim))
trigger = None
for (d1, r1, a1), (d2, r2, a2) in zip(above, above[1:]):
    if a1 and a2 and d1 > breaks[-1]:
        trigger = d2
        break
print(f"spike limit {lim:.3f}; change date {first_single} (R {daily_r[first_single]:.3f}); trigger date {trigger}")
for d, r, a in above:
    if d >= "2026-11-03" and d <= "2026-11-08":
        print(f"  3-day window ending {d}: R {r:.3f} {'ABOVE' if a else ''}")
post = [d for d in days if d >= first_single]
pre = [d for d in days if d < first_single and d not in breaks]
rp = sum(int(red[d]["purchase_click_conversions"]) for d in post) / sum(orders[d][0] for d in post)
ro = sum(orders[d][0] for d in post) / len(post)
rpre = sum(orders[d][0] for d in pre) / len(pre)
print(f"R after change {rp:.3f}; orders per day after {ro:.1f} vs before {rpre:.1f}")
ss = sum(float(red[d]["spend_usd"]) for d in post)
sp = sum(float(r["spend_usd"]) for r in spend if r["date"] in post and r["optimization_event"] == "Purchase")
print(f"spike spend {first_single} to {days[-1]}: {ss:.0f}, Purchase-optimizing {sp:.0f}")
clicks_only = sum(float(r["spend_usd"]) for r in spend if r["optimization_event"] != "Purchase")
print(f"spend of ad groups not optimizing for Purchase, whole period: {clicks_only:.0f}")

nonzero = [d for d in days if int(red[d]["purchase_total_conversions"]) > 0]
avg_val = sum(float(red[d]["purchase_total_value"]) for d in nonzero) / sum(int(red[d]["purchase_total_conversions"]) for d in nonzero)
print(f"Reddit avg value {avg_val:.2f} vs AOV {rev / real:.2f}: ratio {avg_val / (rev / real):.1f}")
print(f"total spend {sum(float(red[d]['spend_usd']) for d in days):.0f}")
