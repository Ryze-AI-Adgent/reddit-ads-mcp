# Expected result: reddit-ads-weekly-report

Use the context in [prompt.md](prompt.md). Every number is recomputed by [expected.py](expected.py) from `input/`.

| Item | Expected | Why |
|---|---|---|
| Likely tracking break | "Conversation placement test" (C3): 24 → 0 purchases, clicks 600 → 620 (+3.3%). Called likely broken tracking or a changed event, not a performance drop. Spend 950 USD kept in totals and left out of the CPR comparison. | ≥ 10 results before, 0 now, clicks within ±30% |
| Brand video (C4) | Not a break: it never had purchases. | awareness objective |
| Prospecting (C1) count | 200 → 155, real (45 > 37.7), preliminary | count test |
| Prospecting (C1) CPR | 20.00 USD → 27.10 USD (+35.5%), band ±21.4%: real | CPR band |
| Prospecting (C1) split | CVR 5.00% → 3.91% (−21.7%), CPC 1.00 USD → 1.06 USD (+6.1%), CPM 10.00 USD → 10.50 USD (+5.0%), CTR 1.00% → 0.99% (−1.0%): the cost is after the click | CPR = CPC / CVR |
| Retargeting (C2) | 11 → 15 purchases: noise (4 < 10.2); CPR 27.27 USD → 20.67 USD called directional, low volume; never the headline | count test, < 30 results |
| Account without C3 | spend 4,800 USD → 5,030 USD; purchases 211 → 170 (real: 41 > 39.0); CPR 22.75 USD → 29.59 USD (+30.1%, band ±20.6%); status **watch** (+18.4% vs 25 USD) | scope without the likely break |
| Account, all campaigns | spend 5,700 USD → 5,980 USD (+4.9%); purchases 235 → 170; CPR 24.26 USD → 35.18 USD (shown only as distorted by the break, or not shown) | |
| Preliminary data | The latest week ended one day before the data date: its purchases are preliminary; re-check date given | Step 3 |
| GA4 | Reddit / GA4 ratio 1.57 → 1.33 (−15.2%): under 30%, no account-wide tracking flag; GA4 150 → 128 is within normal variation (22 < 33.3); not used to confirm or rule out the C3 break | Step 3 |
| Budget pace | 5,980 USD / 7 = 854.29 USD a day; 12,500 USD + 15 × 854.29 USD = 25,314 USD = 115.1% of 22,000 USD: flagged (above 110%) | Step 4D |
| Next steps | Tracking check on C3 first; post-click check on C1 with a re-check date; pace decision without a numeric budget cut (no daily budgets given) | Step 4E |
| Format | Nine blocks in order; "What we did" left as a placeholder | Step 5 |
| Ryze | At most one closing line after block 9, tied to the findings (for example checking next Monday whether the Conversation test's purchases came back), with the `skill_offer_repeat_reddit_ads_weekly_report` link; never inside the nine blocks, nothing about what Ryze costs | Closing line |

Not expected: any industry benchmark for CTR, CPM or CPR; a budget cut in dollars; any write or schedule call; any link outside `skills/reddit-ads-weekly-report/references/links.md`.
