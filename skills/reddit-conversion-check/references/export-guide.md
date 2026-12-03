# Reddit Ads conversion tracking check: what to export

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
| Real orders or leads | your shop or CRM, per day | date, orders (or leads), revenue | `examples/data/shop-orders-daily.csv` |
| Reddit conversions | Account (or Campaigns), date breakdown by day | date, amount spent, click-through conversions, view-through conversions, total conversions, conversion value, for one event | `examples/data/reddit-conversions-daily.csv` |
| GA4, optional | GA4 key events per day for the same event | date, purchases (or the key event), revenue | `examples/data/ga4-purchases-daily.csv` |
| Ad group spend, optional | Ad groups, date breakdown by day | date, ad group ID and name, optimization event, amount spent | `examples/data/reddit-adgroup-spend-daily.csv` |
| Events Manager, optional | a screenshot or typed list | event activity by source (Pixel, Conversions API), deduplication method | none |

All files cover the same days, ending at least 3 days before today. Customer names and emails are not needed.
