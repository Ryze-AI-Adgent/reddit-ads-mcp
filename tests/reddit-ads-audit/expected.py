#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/sample-reddit-ads-performance.csv.

Standard library only. Run from the repository root:
    python tests/reddit-ads-audit/expected.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "input", "sample-reddit-ads-performance.csv"), newline="")))
EARLY = {"2026-09-07", "2026-09-14"}
TARGET = 40.0
NUM = ["spend_usd", "impressions", "destination_clicks", "landing_visits",
       "click_purchases", "view_purchases", "total_purchases"]


def agg(period, **keys):
    out = dict.fromkeys(NUM, 0.0)
    for r in ROWS:
        if (r["week_start"] in EARLY) != (period == "early"):
            continue
        if any(r[k] != v for k, v in keys.items()):
            continue
        for n in NUM:
            out[n] += float(r[n])
    return out


def money(x):
    return f"{x:,.2f} USD"


for p in ("early", "recent"):
    a = agg(p)
    print(f"{p}: spend {money(a['spend_usd'])}, click purchases {a['click_purchases']:.0f}, "
          f"blended {a['total_purchases']:.0f}, click CPA {money(a['spend_usd'] / a['click_purchases'])}, "
          f"blended CPA {money(a['spend_usd'] / a['total_purchases'])}")

r2 = agg("recent", ad_group_id="R2")
print(f"R2 recent: spend {money(r2['spend_usd'])}, blended {r2['total_purchases']:.0f} "
      f"({money(r2['spend_usd'] / r2['total_purchases'])}), views {r2['view_purchases']:.0f} "
      f"({r2['view_purchases'] / r2['total_purchases']:.1%}), clicks {r2['click_purchases']:.0f} "
      f"({money(r2['spend_usd'] / r2['click_purchases'])})")

conv = agg("recent", ad_group_id="R1", placement="Conversation")
feed = agg("recent", ad_group_id="R1", placement="Feed")
for name, a in (("Conversation", conv), ("Feed", feed)):
    print(f"R1 {name} recent: {money(a['spend_usd'])} / {a['click_purchases']:.0f} = "
          f"{money(a['spend_usd'] / a['click_purchases'])}, impressions {a['impressions']:.0f}, "
          f"clicks {a['destination_clicks']:.0f}, CTR {a['destination_clicks'] / a['impressions']:.2%}, "
          f"CPM {money(a['spend_usd'] / a['impressions'] * 1000)}")
print(f"R1 CPA ratio {(conv['spend_usd'] / conv['click_purchases']) / (feed['spend_usd'] / feed['click_purchases']):.2f}x")

for p in ("early", "recent"):
    a = agg(p, ad_group_id="R4")
    print(f"R4 {p}: spend {money(a['spend_usd'])}, CTR {a['destination_clicks'] / a['impressions']:.1%}, "
          f"CPM {money(a['spend_usd'] / a['impressions'] * 1000)}, "
          f"visits/clicks {a['landing_visits'] / a['destination_clicks']:.0%}")
e4, r4 = agg("early", ad_group_id="R4"), agg("recent", ad_group_id="R4")
ctr_e, ctr_r = e4["destination_clicks"] / e4["impressions"], r4["destination_clicks"] / r4["impressions"]
print(f"R4 relative CTR change {(ctr_r - ctr_e) / ctr_e:.0%}")

r3 = agg("recent", ad_group_id="R3")
print(f"R3 recent: spend {money(r3['spend_usd'])}, click purchases {r3['click_purchases']:.0f}, "
      f"expected at target {r3['spend_usd'] / TARGET:.2f} (pause threshold {money(3 * TARGET)})")

r5 = agg("recent", ad_group_id="R5")
print(f"R5 recent: spend {money(r5['spend_usd'])}, purchases {r5['total_purchases']:.0f}, "
      f"{r5['spend_usd'] / TARGET:.2f}x target -> review")

print(f"Observed spend on rows with actions: {money(conv['spend_usd'] + r4['spend_usd'] + r3['spend_usd'])} "
      f"(R1 Conversation + R4 + R3); R2 {money(r2['spend_usd'])} shown separately")
