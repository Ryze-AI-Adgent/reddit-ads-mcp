#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/. Standard library only.
Run from the repository root: python tests/reddit-ads-weekly-report/expected.py
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "input", "reddit-campaigns-weekly.csv"), newline="")))
GA4 = list(csv.DictReader(open(os.path.join(HERE, "input", "ga4-reddit-weekly.csv"), newline="")))
PREV, CUR = "2026-11-02", "2026-11-09"
TARGET, BUDGET, MTD, DAYS_LEFT = 25.0, 22000.0, 12500.0, 15
NUM = ["spend_usd", "impressions", "clicks", "purchases", "purchase_value_usd"]


def tot(week, skip=()):
    out = dict.fromkeys(NUM, 0.0)
    for r in ROWS:
        if r["week_start"] == week and r["campaign_id"] not in skip:
            for n in NUM:
                out[n] += float(r[n])
    return out


def ratios(t):
    s, i, c, p, v = (t[n] for n in NUM)
    return {"cpr": s / p if p else None, "roas": v / s if s else None, "ctr": c / i, "cpc": s / c,
            "cpm": s / i * 1000, "cvr": p / c if c else None}


def count_test(a, b):
    return abs(b - a), 2 * math.sqrt(a + b)


def band(a, b):
    return 2 * math.sqrt(1 / a + 1 / b)


def status(cpr):
    worse = cpr / TARGET - 1
    if worse < -0.10:
        return "ahead"
    if worse <= 0.10:
        return "on target"
    if worse <= 0.25:
        return "watch"
    return "off target"


print("== by campaign ==")
for cid in ("C1", "C2", "C3", "C4"):
    a = next(r for r in ROWS if r["week_start"] == PREV and r["campaign_id"] == cid)
    b = next(r for r in ROWS if r["week_start"] == CUR and r["campaign_id"] == cid)
    ta = {n: float(a[n]) for n in NUM}
    tb = {n: float(b[n]) for n in NUM}
    ra, rb = ratios(ta), ratios(tb)
    pa, pb = ta["purchases"], tb["purchases"]
    line = f"{cid} {a['campaign_name']}: spend {ta['spend_usd']:.0f} -> {tb['spend_usd']:.0f}; purchases {pa:.0f} -> {pb:.0f}"
    if pa or pb:
        d, lim = count_test(pa, pb)
        line += f"; count change {d:.0f} vs {lim:.1f} -> {'real' if d > lim else 'noise'}"
    clicks_change = tb["clicks"] / ta["clicks"] - 1
    line += f"; clicks {clicks_change:+.1%}"
    if pa >= 10 and (pb == 0 or pb <= 0.3 * pa) and abs(clicks_change) <= 0.30:
        line += "; LIKELY TRACKING BREAK"
    if ra["cpr"] and rb["cpr"]:
        ch = rb["cpr"] / ra["cpr"] - 1
        bd = band(pa, pb)
        lab = "directional, low volume" if min(pa, pb) < 30 else ("real" if abs(ch) > bd else "flat")
        line += f"; CPR {ra['cpr']:.2f} -> {rb['cpr']:.2f} ({ch:+.1%}, band {bd:.1%}, {lab})"
        line += (f"; CPC {ra['cpc']:.4f} -> {rb['cpc']:.4f} ({rb['cpc'] / ra['cpc'] - 1:+.1%}); CVR {ra['cvr']:.2%} -> {rb['cvr']:.2%} "
                 f"({rb['cvr'] / ra['cvr'] - 1:+.1%}); CPM {ra['cpm']:.2f} -> {rb['cpm']:.2f} ({rb['cpm'] / ra['cpm'] - 1:+.1%}); "
                 f"CTR {ra['ctr']:.2%} -> {rb['ctr']:.2%} ({rb['ctr'] / ra['ctr'] - 1:+.1%}); ROAS {ra['roas']:.2f} -> {rb['roas']:.2f}")
    print(line)

print("== account ==")
for label, skip in (("all campaigns", ()), ("without C3", ("C3",))):
    a, b = tot(PREV, skip), tot(CUR, skip)
    ra, rb = ratios(a), ratios(b)
    pa, pb = a["purchases"], b["purchases"]
    d, lim = count_test(pa, pb)
    ch = rb["cpr"] / ra["cpr"] - 1
    print(f"{label}: spend {a['spend_usd']:.0f} -> {b['spend_usd']:.0f} ({b['spend_usd'] / a['spend_usd'] - 1:+.1%}); "
          f"purchases {pa:.0f} -> {pb:.0f} ({d:.0f} vs {lim:.1f}, {'real' if d > lim else 'noise'}); "
          f"CPR {ra['cpr']:.2f} -> {rb['cpr']:.2f} ({ch:+.1%}, band {band(pa, pb):.1%}); "
          f"value {a['purchase_value_usd']:.0f} -> {b['purchase_value_usd']:.0f}; ROAS {ra['roas']:.2f} -> {rb['roas']:.2f}; "
          f"status {status(rb['cpr'])} ({rb['cpr'] / TARGET - 1:+.1%} vs {TARGET:.0f} USD)")

print("== GA4 reddit / paid ==")
for g, wk in zip(GA4, (PREV, CUR)):
    plat = tot(wk)["purchases"]
    print(f"{wk}: GA4 purchases {g['purchases']}, Reddit-reported {plat:.0f}, ratio {plat / float(g['purchases']):.2f}")
r0 = tot(PREV)["purchases"] / float(GA4[0]["purchases"])
r1 = tot(CUR)["purchases"] / float(GA4[1]["purchases"])
d, lim = count_test(float(GA4[0]["purchases"]), float(GA4[1]["purchases"]))
print(f"ratio change {r1 / r0 - 1:+.1%}; GA4 count change {d:.0f} vs {lim:.1f}")

print("== pace ==")
daily = tot(CUR)["spend_usd"] / 7
proj = MTD + daily * DAYS_LEFT
print(f"avg daily last 7 days {daily:.2f}; projected {proj:.0f} = {proj / BUDGET:.1%} of {BUDGET:.0f}")
