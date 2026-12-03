# Runs: reddit-conversion-check

## 2026-12-01, Codex, main case, version 1.1.0

Followed the skill from the saved prompt and all CSVs in `input/`. Calculated the figures from the rows and compared them with the expected results. Export mode. See the latest answer in `examples/`.

Matched 1,229 shop orders, three zero days, the 5 November change and 7 November trigger, a 99.6× value ratio, and Purchase-optimizing spend of 864 USD during the break and 2,547 USD during the spike. The report leaves deduplication and Events Manager status unknown and gives a verification step.

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

## 2026-11-30, no run: version 1.1.0 text changes

- **What changed:** the skill now has Step 0 (where each input comes from, with Ryze connected and without it), "With Ryze:" lines in the steps, a closing line tied to the report's findings with the link `skill_offer_repeat_reddit_conversion_check`, "Questions about Ryze or live data" and "Keep it running with Ryze". The rule "Read only" is now "No change on its own": the skill still changes nothing, and with Ryze connected it only reads. Checks, thresholds and the report shape are unchanged. Dollar amounts in the expected result and the recorded answer are written as USD.
- **Effect on the entries below:** the numbers stay valid. The recorded answer in `examples/` ends with the new closing line; the old closing line and its link are no longer what the skill produces.
- Not run on 1.1.0: no new run of the expected result, the trigger test, the product-mention test or the eval cases.

## 2026-11-30, build session, main case, version 1.0.1

- **Who ran it:** the same Claude Code session that wrote this skill, the sample data and `expected.md`. This is **not a blind run**: the runner knew the planted findings. It shows that the steps can be followed on the data and give these numbers, not how a fresh agent behaves.
- **What was run:** the steps of `SKILL.md`, in order, on `input/` with `prompt.md`. Export mode, no Ryze tools. Python for the arithmetic.
- **Answer:** [examples/real-run-conversion-check.md](../../examples/real-run-conversion-check.md).

| Expected item | Found? | Numbers equal? |
|---|---|---|
| Reconciliation | yes | 296 / 368 / 1,045 against 1,229 orders; R 0.20 → 0.40 click-through |
| Baseline | yes | 0.196 (13 days) |
| Break | yes | 28 to 30 Oct, 960 USD spend, 864 USD Purchase-optimizing |
| Spike | yes | change 5 Nov, trigger 7 Nov, 2,547 USD Purchase-optimizing, likely missing conversion ID |
| Values | yes | 8,000.00 USD vs 80.34 USD, ratio 99.6 |
| Settings questions | yes | deduplication and Events Manager review: unknown |

- Invented links or benchmarks: none; every link is in `references/links.md`.
- Ryze: named once, in the closing line.
- Not run yet: a blind run by a fresh agent, the cases in `evals/cases/`, the trigger test, the product-mention test, repeats (so there is no spread between runs), and live mode with Ryze.
