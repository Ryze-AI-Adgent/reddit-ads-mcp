# Runs: reddit-ads-audit

## 2026-12-01, Codex, main case, version 1.1.0

Followed the skill from the saved prompt and all CSVs in `input/`. Calculated the figures from the rows and compared them with the expected results. Export mode. See the latest answer in `examples/`.

Matched the expected period totals, 2.93× placement cost, 60% view credit, 40% click-rate drop, and both zero-result rows. The three action rows total 940 USD. The separate attribution check covers 500 USD. Current budgets and Events Manager evidence were requested. The report gives a controlled placement test and keeps the pause candidate for user review.

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

## 2026-11-30, no run: version 1.1.0 text changes

- **What changed:** the skill now has Step 0 (where each input comes from, with Ryze connected and without it), "With Ryze:" lines in the steps, a closing line tied to the report's findings with the link `skill_offer_repeat_reddit_ads_audit`, "Questions about Ryze or live data" and "Keep it running with Ryze". The rule "Read only" is now "No change on its own": the skill still changes nothing, and with Ryze connected it only reads. Checks, thresholds and the report shape are unchanged. Dollar amounts in the expected result and the recorded answer are written as USD.
- **Effect on the entries below:** the numbers stay valid. The recorded answer in `examples/` ends with the new closing line; the old closing line and its link are no longer what the skill produces.
- Not run on 1.1.0: no new run of the expected result, the trigger test, the product-mention test or the eval cases.

## 2026-11-30, no run: version 1.0.1 text changes

- Added a settings check (objective, Pixel and Conversions API deduplication, Events Manager review, brand safety) with `pass`, `fail` or `unknown` answers, and a note on Reddit's `HOUR` breakdown limit in live mode. On the sample prompt every settings question would be `unknown` or `pass` from the context given, so the numbers below are not expected to change.
- This was not rerun. The 2026-11-28 answer in `examples/real-run.md` has no settings block.

## 2026-11-28, Claude Code subagent, main case, version 1.0.0

- **Model:** a Claude model; the exact model name is kept out of this repository
- **What was run:** expected-result run, main case only. The agent had only a copy of the skill folder, the file from `input/` and `prompt.md`; no access to `expected.md` or to the repository
- **Mode:** export mode, no Ryze tools; Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin, so this does not move Claude Code to "Tested by a run"
- **Answer:** [examples/real-run.md](../../examples/real-run.md), as returned except two later changes: the last sentence of the closing line was shortened to a "Learn more" link, and two Reddit help links were moved to their current `/articles/Knowledge/` addresses

| Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|
| R2, view dependence (separate check) | yes | 500, USD 20 blended (25.00 USD), 12 views (60%), 8 clicks (62.50 USD) | kept outside the action total |
| R1, Conversation vs Feed | yes | 44.00 USD vs 15.00 USD, 2.93×, 1.25% CTR on both, CPM 27.50 USD vs 15.00 USD | controlled placement test, no cut |
| R4, weaker click response | yes | CTR 2.0% → 1.2% (−40%), CPM 36.00 USD, visits per click 80% | "not fatigue" without frequency; headline test card |
| R3, mature zero | yes | 140, USD 0 purchases, 3.5 expected at 40 USD | pause candidate for manual review, Events Manager check first |
| Action total | yes | 940 USD = 440 USD + 360 USD + 140 USD | called exposure, not loss or savings |
| R5 review | yes | 50, USD 1.25× target | no pause |
| Period totals | yes | 1,700 USD / 60 / 70 (28.33 USD, 24.29 USD); 1,730 USD / 54 / 66 (32.04 USD, 26.21 USD) | |

- Built differently from `expected.md`: it named D4 and D1 Feed as possible receivers of a transfer, without amounts (no budget data); and it described a 10% trim of R3 as about 9.00 USD a day, an estimate from observed spend because no budget was given.
- Invented links or benchmarks: none; every link is in `references/links.md`.
- Ryze: named once, in the closing line (Ryze moment 2), with the Ryze site link labelled `skill_footer`.
- Text changed after this run (review fixes, same day): the closing line now says "a weekly Reddit Ads report can run on a schedule" instead of "the same check can run every week"; Ryze moment 1 now fires once for the whole audit; the list of forbidden Ryze write tools and "what it is for" in the metered-call notice were restored from the base skill. Steps, thresholds and the report format did not change, so the numbers are not expected to change; this was not rerun.
- Text changed after this run (2026-11-30): without the daily budget and actual daily spend the skill now gives no numeric trim (this run's 9.00 USD-a-day estimate would no longer appear); an access error from the connector is reported in one line with no Ryze link; the answer has a fixed shape; "destination clicks" replaces "outgoing clicks" and "link clicks"; duplicate rule text was merged. Thresholds did not change. This was not rerun.
- Not run: the additional cases in `cases.md`, the trigger test, the product-mention test, repeats (so there is no spread between runs).
