# Reddit Ads audit: what to export

## How to download from the Reddit Ads dashboard

1. Open the Reddit Ads dashboard and choose the level: Campaigns, Ad groups or Ads.
2. Turn off date comparison. Downloads and breakdowns need it off.
3. Set the date range.
4. Under Columns, pick the metrics listed below.
5. Add the breakdown named below (date, placement), if any.
6. Download the current view as a CSV. Repeat for a second date range with the same filters, columns and breakdown when the skill asks for two.

Reddit's help page for these controls: [Dashboard controls and export](https://business.reddithelp.com/articles/Knowledge/the-dashboard). Menu names can change; if a step does not match what you see, tell us through the "Wrong result" issue link in `links.md`.

Note the currency, the time zone and the attribution setting (by default 28-day click and 1-day view, unless the account was changed). They must be the same in every file.

## Files

| File | Level and breakdown | Columns | Sample file |
|---|---|---|---|
| Two 14-day periods | Ads (or Ad groups), by placement, by week | week, campaign ID, ad group ID, ad ID, placement, amount spent, impressions, destination clicks, landing page visits, click-through purchases, view-through purchases, total purchases | `examples/data/sample-reddit-ads-performance.csv` |

Use the event you optimize for (Purchase, Lead or SignUp) in place of purchases. Keep click-through and view-through conversions in separate columns.
