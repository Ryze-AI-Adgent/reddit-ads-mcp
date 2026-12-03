# Reddit Ads weekly report: what to export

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
| Campaigns, both weeks (or months) | Campaigns, date breakdown by week (or month) | week start, week end, campaign ID and name, objective, optimization event, amount spent, impressions, clicks, purchases, purchase value | `examples/data/reddit-campaigns-weekly.csv` |
| Month-to-date spend (for budget pace) | Account or campaigns, the month so far | amount spent; or one number typed in the chat | in the prompt |
| GA4, optional | GA4 Reports > Acquisition > Traffic acquisition, session source / medium | session source / medium, sessions, purchases (or the main key event), revenue | `examples/data/ga4-reddit-weekly.csv` |
