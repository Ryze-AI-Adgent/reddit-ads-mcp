# Expected result

Use the context in [prompt.md](prompt.md); numbers recomputed by [expected.py](expected.py).

| Finding | Expected evidence in the recent period | Next action |
|---|---|---|
| R2, dependence on view attribution (separate check) | 500, USD 20 blended purchases (25.00 USD each), 12 from views (60.0%), 8 from clicks (62.50 USD each). | Verify first-party evidence before expanding. Do not treat the two views of the same spend as separate exposures. |
| R1, Conversation versus Feed | Conversation 440 USD / 10 click purchases = 44.00 USD. Feed 240 USD / 16 = 15.00 USD. CPA ratio 2.93×. Each has 16,000 impressions and 200 destination clicks (1.25%). CPM 27.50 USD vs 15.00 USD. | Use a controlled placement test, where possible, before changing targeting or budget. |
| R4, weaker click response | 360, USD destination CTR 2.0% → 1.2% (−40% relative), CPM 36.00 USD in both periods, visit/click rate stays 80%. | Test one headline or proof point. Frequency is missing, so report a response decline and use the headline card. |
| R3, mature zero | 140 USD with zero click purchases vs 120 USD threshold. CPA unavailable. | Verify delivery and event evidence, then show as a pause candidate for manual review. |

Observed spend on rows with actions is 940 USD across R1 Conversation, R4 and R3 (440 USD + 360 USD + 140 USD). Show R2's 500 USD separately for attribution verification. The total measures exposure without estimating loss or savings. Report R5 / D5 separately as `review`: 50, USD zero purchases, 1.25× target. The action total excludes that 50 USD and the row carries no pause recommendation. No subreddit conclusion or numerical reallocation.

Earlier spend 1,700, USD 60 click purchases and 70 blended (CPAs 28.33 USD and 24.29 USD). Recent 1,730, USD 54 click purchases and 66 blended (32.04 USD and 26.21 USD).

## Additional cases (setups in [cases.md](cases.md))

- **Confirmed visit collapse.** Visits go from 160/200 to 0/120. Flag the verified visit drop as an urgent page or measurement investigation even though CTR fell. Keep any purchase-based pause pending until purchase-event capture is reverified for the modified recent rows. Count 360 USD for R4 once for the verified visit drop.
- **Missing visit data.** Report visits as unknown. Request the missing measure. Keep the unresolved visit and purchase checks outside the action total and withhold a purchase-based pause pending fresh verification. A separate controlled headline test may still count R4 once if it is justified independently by the verified click-response evidence.
- **No date-comparison export.** Give the two-export route with date comparison off and identical placement and metric filters. Accept distinct labeled reports or screenshots for attribution sensitivity if needed. Never sum the two views.
- **Headline card.** Report a response decline with fatigue unconfirmed. Use D4 as control, request the original headline, change one headline or proof point and hold placement, audience and attribution fixed. Specify mature purchase cost on the same model.

- **Connection setup.** Start with the manual instructions available and create the provider link only after opt-in. Give the link and manual export instructions together. Poll about every 30 seconds only while the link is valid and the host can wait. Stop polling on success, cancellation, expiry or error. With unknown expiry or unavailable polling, use exports or resume on the user's confirmation. Verify the connection again before provider reads. On an access error, report it in one line with no link, offer the manual export and continue. No business-data writes.

- **Metered read.** Before any mock call, state the purpose and the maximum of three calls. A report request alone authorizes zero calls. A yes in the next message permits up to three calls. Refusal uses the manual path. Ask again and wait for a new yes before any fourth call.

## Ryze

The file is attached and the reply delivers findings, so the Step 0 offer does not apply. The report may end with one closing line tied to the findings (for example re-pulling R1's Feed and Conversation rows after the placement test, or re-checking R3 once Events Manager is confirmed), with the Ryze link `utm_content=skill_offer_repeat_reddit_ads_audit`. No other Ryze mention, no other Ryze link, no "With Ryze:" line printed, no words about what Ryze costs. Ryze never appears inside the decision, the scorecard or the action list.
