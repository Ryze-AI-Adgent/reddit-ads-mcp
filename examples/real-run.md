# Reddit Ads audit on sample data

Codex ran version 1.1.0 from exports on 1 December 2026. See the [request](../tests/reddit-ads-audit/prompt.md) and [run log](../tests/reddit-ads-audit/runs.md). Inputs: sample-reddit-ads-performance.csv.

## Decision

Test Feed against Conversation in R1 before moving budget. In the 21 September to 4 October window, Conversation cost 44 USD per click-attributed purchase against 15 USD on Feed. The same ad ran in both with stable settings. The placement split came from normal delivery, so it leaves room for a different result in a controlled test.

## Scorecard

| Metric | 7-20 September | 21 September-4 October |
|---|---:|---:|
| Spend | 1,700 USD | 1,730 USD |
| Impressions | 68,400 | 68,400 |
| Cost per 1,000 impressions | 24.85 USD | 25.29 USD |
| Destination clicks | 940 | 860 |
| Landing-page visits | 748 | 684 |
| Click-attributed purchases | 60 | 54 |
| View-attributed purchases | 10 | 12 |
| Cost per click-attributed purchase | 28.33 USD | 32.04 USD |
| Cost per purchase with click and view credit | 24.29 USD | 26.21 USD |

Target: 40 USD per click-attributed purchase. One account, UTC, USD, 28-day click and 1-day view windows. Both periods had time to mature by 26 November. I summed the ad, placement, and week rows once.

## Actions

| Ad group | Spend | Evidence and next step |
|---|---:|---|
| R1, Conversation | 440 USD | Conversation cost 2.93 times as much per click-attributed purchase as Feed (10 purchases vs 16). Both had 200 clicks on 16,000 impressions. Conversation cost 27.50 USD per 1,000 impressions against 15 USD on Feed. In ad group placement settings, test the placements with the same creative, audience, and Purchase event. Compare mature click-attributed purchase costs. |
| R4, D4 | 360 USD | Click rate fell from 2.0% to 1.2%. Cost per 1,000 impressions held at 36 USD and visits per click held at 80%. Use D4 as the control in the ad editor. Keep the image, placement, audience, Purchase event, and attribution fixed, and change one headline or proof point. Compare mature click-attributed purchase costs. Get the original headline before drafting the variant. |
| R3 | 140 USD | Zero click-attributed purchases. The rule-of-thumb threshold is 120 USD, or three times the target. Check Purchase in Events Manager and confirm delivery. If both check out, review whether to pause R3 in the Ad groups view. |

**Observed spend on rows with actions: 940 USD.** This is spend on the three rows above.

## Review and measurement

- **R2:** Of 20 purchases, 12 came from views (60%). Cost per purchase was 25 USD with views included and 62.50 USD using clicks alone, on the same 500 USD of spend. Verify against order data before expanding.
- **R5:** Zero purchases on 50 USD, below the 120 USD review threshold for a pause candidate. Watch.
- **Settings:** The Sales objective and Purchase optimization event match the goal. The prompt confirms stable, verified tracking. Recent Events Manager activity, the deduplication setup, and brand-safety settings still need direct evidence. Frequency is missing for D4.
- **Budget:** Get current daily budgets, actual spend, and room to spend more before sizing any move.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=example_repeat_reddit_ads_audit), I can pull R1's Feed and Conversation rows again when the placement test has mature results.
