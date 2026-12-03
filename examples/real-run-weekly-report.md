# Reddit Ads weekly report on sample data

Codex ran version 1.1.0 from exports on 1 December 2026. See the [request](../tests/reddit-ads-weekly-report/prompt.md) and [run log](../tests/reddit-ads-weekly-report/runs.md). Inputs: reddit-campaigns-weekly.csv and ga4-reddit-weekly.csv.

## 1. Subject line

Reddit Ads, 9-15 November | Cost per purchase up 30% outside the tracking issue

## 2. Summary

Reddit recorded 170 purchases, down from 235. The Conversation test stopped reporting purchases while clicks held steady, and fewer people bought after clicking a prospecting ad. Check tracking first, then review the prospecting landing page and the remaining November budget.

## 3. Data health

The Conversation test fell from 24 reported purchases to zero while clicks rose from 600 to 620. Tracking or the selected event may have changed. The 950 USD of spend stays in the overall total. The cost comparison below leaves that campaign out of both weeks. The latest week's purchases are preliminary.

## 4. Key numbers

| Metric | 2-8 Nov | 9-15 Nov | Change |
|---|---:|---:|---|
| Total spend | 5,700 USD | 5,980 USD | Up 5% |
| Total reported purchases | 235 | 170 | Down 28%, affected by the likely tracking break |
| Cost per purchase, outside the Conversation test | 23 USD | 30 USD | Up 30%, outside the 21% variation band. Watch against the 25 USD target. |
| Reported purchase value, outside the Conversation test | 17,000 USD | 13,750 USD | Down 19% |
| Return per ad dollar, outside the Conversation test | 3.54 | 2.73 | Down 23%, observed |

Outside the Conversation test, purchases fell from 211 to 170 on spend of 4,800 USD and 5,030 USD. That drop exceeds the count screen by two purchases. At the recent pace of about 854 USD a day, November would end at about 25,314 USD, or 115% of the 22,000 USD budget.

## 5. By campaign

| Campaign | Spend | Purchases | Cost per purchase | Comment |
|---|---:|---:|---:|---|
| Prospecting · Tech interests | 4,000 → 4,200 USD | 200 → 155 | 20 → 27 USD | Up 36%, above the variation band |
| Retargeting · Site visitors | 300 → 310 USD | 11 → 15 | 27 → 21 USD | Low volume. The purchase change is within normal variation. |
| Conversation placement test | 900 → 950 USD | 24 → 0 | 38 USD → unavailable | Check tracking or a changed event |
| Brand video | 500 → 520 USD | 0 → 0 | Unavailable | Awareness campaign |

## 6. What changed and why

The prospecting purchase rate fell from 5.0% to 3.9%, while cost per click rose 6%. The larger change came after the click. Check whether the landing page, checkout, or Purchase tracking changed. The exports show the drop in purchase rate.

The Conversation test had 3% more clicks and zero reported purchases. Look for an event change or a drop in event activity before using this campaign's purchase count to judge performance.

## 7. What we did

[Account manager: add what changed this week.]

## 8. Next steps

1. Check the Conversation test's selected Purchase event and latest activity in Events Manager. Pull the numbers again on 23 November.
2. Check the prospecting path from landing page to purchase and compare the same metrics on 23 November.
3. Review the projected 3,314 USD above November's budget. Check current daily budgets and spend before setting a cut.

## 9. Notes on the data

Reddit Ads and GA4 traffic acquisition, as of 16 November. USD, UTC, 28-day click and 1-day view attribution in Reddit. GA4 recorded 150 then 128 purchases from Reddit. That change is within the expected variation. The Reddit-to-GA4 ratio moved from 1.57 to 1.33, below the 30% flag. GA4 covers Reddit traffic as a whole. Re-check the latest week as conversions arrive.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=example_repeat_reddit_ads_weekly_report), I can pull the 23 November numbers and check first whether the Conversation test has started reporting purchases again.
