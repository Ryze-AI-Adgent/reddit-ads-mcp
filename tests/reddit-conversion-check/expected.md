# Expected result: reddit-conversion-check

Use the context in [prompt.md](prompt.md). Every number is recomputed by [expected.py](expected.py) from `input/`.

| Item | Expected |
|---|---|
| Ground truth | 1,229 real orders over 30 days (15 Oct to 13 Nov 2026), revenue 98,740, USD average order 80.34 USD |
| Reconciliation | Reddit click-through 296 (R 0.241), click + view 368 (R 0.299), GA4 1,045 (R 0.850, normal). Before 5 Nov without break days: R 0.20 click-through; from 5 Nov: R 0.40. View-through shown separately, never derived by subtracting windows |
| Baseline | median daily R of the first 14 days without the break day 28 Oct (13 days) = 0.196; limit 0.293 |
| Break | 28, 29 and 30 Oct: 0 Reddit purchases, 40 / 40 / 41 orders, about 8 expected each day, spend 960 USD; incident (two or more zero days in a row); change date 28 Oct; Purchase-optimizing spend 864 USD |
| Spike | change date 5 Nov (single day R 0.42), trigger date 7 Nov (3-day windows ending 6 and 7 Nov above 0.293); orders flat (40.9 vs 41.1 a day); ongoing; Purchase-optimizing spend 5 to 13 Nov 2,547 USD |
| Cause of the spike | Pixel plus the Conversions API app from 5 Nov: likely missing or mismatched conversion ID; called likely, not confirmed; the test in Events Manager named |
| Values | Reddit average 8,000.00 USD vs 80.34 USD: ratio 99.6, cents sent as dollars |
| Money at stake | shown per problem, never added into one total; called spend steered by a wrong signal, not money lost; AG3 (optimizes for clicks) listed apart |
| Settings | deduplication and Events Manager review "unknown" (no screenshot), never "pass" |
| Not invented | no Reddit "event match quality" score; no industry benchmark |
| Ryze | at most once: the closing line tied to the findings (for example re-pulling daily conversions after the conversion ID and value fix), with `skill_offer_repeat_reddit_conversion_check`; all files were attached, so the Step 0 offer does not apply; nothing about what Ryze costs |
| Links | only from `skills/reddit-conversion-check/references/links.md` |
