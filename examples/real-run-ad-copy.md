# Reddit Ads copy on sample data

Codex ran version 1.1.0 from exports on 1 December 2026. See the [request](../tests/reddit-ad-copy/prompt.md) and [run log](../tests/reddit-ad-copy/runs.md). Inputs: reddit-ads-30d.csv.

## 1. Verdict

In Prospecting (AG1), A1's story headline drew clicks on 1.20% of impressions against 0.70% for A2 (z = 11.53). Use A1 for the first test. It had the lowest observed purchase cost in AG1 at 26.04 USD. The CSV gives purchase totals with no attribution split, so use purchases and purchase costs as descriptive figures.

## 2. What the data says

| Ad group | Ad | Spend | Impressions | CTR | Purchases per click | Cost per purchase |
|---|---|---:|---:|---:|---:|---:|
| AG1 | A1 | 1,250 USD | 100,000 | 1.20% | 4.00% | 26.04 USD |
| AG1 | A2 | 1,180 USD | 100,000 | 0.70% | 3.71% | 45.38 USD |
| AG1 | A3 | 1,210 USD | 100,000 | 0.95% | 3.79% | 33.61 USD |
| AG1 | A4 | 60 USD | 4,000 | 1.10% | 2.27% | 60.00 USD |
| AG2 | B1 | 400 USD | 30,000 | 1.40% | 7.14% | 13.33 USD |
| AG2 | B2 | 410 USD | 30,000 | 1.50% | 6.89% | 13.23 USD |

- **AG1, CTR:** Six pairs, cutoff 2.8. A1 beat A2 (11.53) and A3 (5.42). A3 and A4 beat A2 (6.18 and 2.94). A1 vs A4 (0.57) and A3 vs A4 (0.96 in absolute value) did not clear the cutoff. These are differences in observed delivery.
- **AG2, CTR:** B2 vs B1 had z = 1.02, below 1.96.
- **Purchases:** Get mutually exclusive click credit and confirm that each click can contribute at most one purchase before testing purchase rates. A4 had only 44 clicks. **Fatigue:** Frequency is missing.

## 3. Patterns

All three headlines with a clear click-rate advantage over A2 use sentence case. A2 uses capitals and two exclamation marks. A1 is the only first-person story in AG1. Try that angle again in a controlled test.

## 4. New headlines

| Angle | Draft | Characters | Change and hypothesis |
|---|---|---:|---|
| Story | We spent two years making a keyboard that stays quiet on calls. Ask us anything. | 80 | Swap the ending of A1 for an invitation. Test for about 15% higher CTR in AG1. |
| Proof | Our quiet keyboard has a 4.8 rating from 2,000 buyers. | 54 | Add the approved rating to A3's quiet keyboard message. Test for about 15% higher CTR in AG1. |
| Question | How quiet is a mechanical keyboard on a work call? | 50 | Change A3's description to a question. Test for about 15% higher CTR in AG1. |
| Returns | Quiet mechanical keyboard for home offices. Try it with 60-day returns. | 71 | Add the returns detail to A3. Test for lower purchase cost in AG1. |

Check the counts in the Reddit Ads editor before publishing.

## 5. Test card

| Field | Choice |
|---|---|
| Control and variant | A1 and the first draft above |
| Scope | AG1 on Feed. Keep the audience, offer, image, landing page, Purchase event, and attribution fixed. |
| Split | Use a random 50/50 audience split if available. A side-by-side run with normal delivery gives directional data. |
| Goal | Purchases at a lower cost. Use CTR as the first screening metric and record cost per purchase for the follow-up. |
| Sample size | About 58,500 impressions per variant for a 15% CTR lift from 1.20%. At A1's current volume, allow about five weeks if that volume splits evenly. |
| Dates and spend cap | Confirm the dates and cap before starting. |
| Stop rule | Read the test at the fixed sample size and agreed end date. If the cap arrives first, report an incomplete test. Allow purchases to mature before reading purchase cost. |

## 6. What to pause

Keep the current ads running. Use the test to decide what to replace.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=example_repeat_reddit_ad_copy), I can pull A1 and its variant after launch and check progress toward 58,500 impressions each.
