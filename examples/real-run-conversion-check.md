# Reddit Ads conversion check on sample data

Codex ran version 1.1.0 from exports on 1 December 2026. See the [request](../tests/reddit-conversion-check/prompt.md) and [run log](../tests/reddit-conversion-check/runs.md). Inputs: shop-orders-daily.csv, reddit-conversions-daily.csv, ga4-purchases-daily.csv, and reddit-adgroup-spend-daily.csv.

## Verdict

Use the shop's 1,229 orders as the reference for 15 October to 13 November. Reddit reported zero purchases on 28-30 October despite about eight expected each day. A second issue began on 5 November, when the Conversions API app was added and the click-attributed count roughly doubled relative to orders. Ad groups optimizing for Purchase spent 2,547 USD during that spike. Check deduplication and purchase values before using these figures for budget or bidding decisions.

## Reconciliation

| Source | Count | Shop orders | Ratio | Readout |
|---|---:|---:|---:|---|
| Reddit Ads, click-attributed | 296 | 1,229 | 0.241 | Break and spike in the daily series |
| Reddit Ads, with view credit | 368 | 1,229 | 0.299 | Includes 72 view-attributed purchases |
| GA4 | 1,045 | 1,229 | 0.850 | Within the 0.80-1.02 screening band |

All four files use UTC and USD. Reddit windows are 28-day click and 1-day view. Recent Reddit counts can still change. The daily ratio is Reddit click purchases divided by shop orders. The median for the first 14 days, excluding the break day in that window, was 0.196 across 13 days. The spike threshold was 0.293.

## Timeline

| Issue | Change date | Trigger date | Evidence |
|---|---|---|---|
| Zero count | 28 Oct | 29 Oct | 0 purchases on 28-30 Oct. The shop recorded 40, 40, and 41 orders. Expected Reddit counts were 7.8, 7.8, and 8.0. |
| Spike | 5 Nov | 7 Nov | The daily ratio hit 0.421 on 5 Nov. Three-day ratios ending on 6 and 7 Nov were 0.331 and 0.397. Shop orders averaged 41.1 a day before the change, excluding the break, and 40.9 after. Reddit's click ratio rose from about 0.20 to 0.40. |

## Findings

1. **Possible duplicate purchases, 5-13 November.** Purchase-optimizing ad groups spent 2,547 USD. The click-optimized group spent 283 USD. In the app and pixel setup, check that each order sends the same conversion ID from both sources. The spike starts on the day the app was added. Confidence: likely.
2. **Purchase values about 100 times too high.** Reddit reported 2,944,000 USD across 368 purchases, or 8,000 USD each. The shop recorded 98,740 USD, or 80.34 USD an order. The ratio is 99.6. Purchase-optimizing ad groups spent 8,487 USD across the period. Confirm whether any use value-based bidding before assigning spend to this issue. Check that the Purchase payload uses currency units, for example 80 USD instead of 8,000 cents. The discrepancy is observed and the unit error is likely.
3. **Zero-count incident, 28-30 October.** Purchase-optimizing ad groups spent 864 USD. The click-optimized group spent another 96 USD. Check deployment and event history for those dates to confirm why reports went to zero. Confidence: incident observed, cause unknown.

## What was missing

Deduplication settings and Events Manager activity are **unknown**. Get a screenshot that shows Purchase activity by source and the deduplication setup. The spend figures measure exposure to the tracking issues.

## Test and re-check

Use one test purchase and check that Pixel and Conversions API send the same ID, the right value and currency, and one counted event in [Events Manager](https://business.reddithelp.com/articles/Knowledge/Events-Manager). Pull the first seven complete days after the fix once three more days have passed. Check whether the click ratio returns near 0.20 and the value per purchase returns near the shop average.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=example_repeat_reddit_conversion_check), I can pull daily Reddit, GA4, and Shopify counts after the fix and check the ratio again.
