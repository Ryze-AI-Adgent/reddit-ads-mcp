# Expected result: reddit-ad-copy

Use the context in [prompt.md](prompt.md). Every number is recomputed by [expected.py](expected.py) from `input/`.

| Item | Expected |
|---|---|
| AG1 CTR | A1 1.20%, A4 1.10%, A3 0.95%, A2 0.70%; all four ≥ 1,000 impressions, 6 pairs, limit \|z\| ≥ 2.8 |
| AG1 CTR results | A1 vs A2 z = 11.53, A1 vs A3 z = 5.42, A3 vs A2 z = 6.18, A4 vs A2 z = 2.94: proven. A1 vs A4 z = 0.57, A3 vs A4 z = 0.96: no proven difference |
| AG1 purchase rate | A1 4.00%, A2 3.71%, A3 3.79%, A4 2.27%. Report these as ratios only. The CSV gives purchase totals with no attribution split or one-purchase-per-click definition. |
| Cost per purchase | observed only: A1 26.04 USD (48 on 1,250 USD), A3 33.61 USD, A2 45.38 USD, A4 60.00 USD (1 purchase); never called proven |
| AG2 | B1 vs B2: absolute CTR z = 1.02, one pair, cutoff 1.96. No clear CTR difference. Purchase rates are descriptive. |
| Statuses | Name the metric for each difference. Treat normal ad delivery as a reason to run a controlled test. |
| Pause list | empty: nothing lost a controlled test; A2 not paused |
| Fatigue | not checked (no frequency); no fatigue claim |
| New headlines | in Reddit voice: no capitals, no "SHOP NOW", no em dashes, no "best" or "#1"; each with a character count; claims only from the brief or the data, anything else marked `[needs proof]`; no Reddit character limit stated from memory |
| Hypotheses | each names the metric, the control and the expected direction |
| Test card | Control A1, one change, randomized split where available, fixed audience and settings, agreed cutoff and fixed final read. About 58,548 impressions per variant for a 15% CTR lift at p = 1.20%. |
| Ryze | at most once: the closing line tied to the test card (for example pulling A1 and the new variant weekly until the sample size), with `skill_offer_repeat_reddit_ad_copy`; nothing about what Ryze costs |
| Links | Use the skill's references and its closing link. |
