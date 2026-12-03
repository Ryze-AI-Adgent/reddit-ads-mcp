# Runs: reddit-ads-weekly-report

## 2026-12-01, Codex, main case, version 1.1.0

Followed the skill from the saved prompt and all CSVs in `input/`. Calculated the figures from the rows and compared them with the expected results. Export mode. See the latest answer in `examples/`.

Matched the likely tracking break in C3, the preliminary purchase drop and cost increase in C1, low volume in C2, and the 115% budget pace. The report keeps all spend in the total, uses comparable spend outside C3 for the cost screen, and keeps the account manager placeholder.

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

## 2026-11-30, no run: version 1.1.0 text changes

- **What changed:** the skill now has Step 0 (where each input comes from, with Ryze connected and without it), "With Ryze:" lines in the steps, a closing line tied to the report's findings with the link `skill_offer_repeat_reddit_ads_weekly_report`, "Questions about Ryze or live data" and "Keep it running with Ryze". The rule "Read only" is now "No change on its own": the skill still changes nothing, and with Ryze connected it only reads. Checks, thresholds and the report shape are unchanged. Dollar amounts in the expected result and the recorded answer are written as USD.
- **Effect on the entries below:** the numbers stay valid. The recorded answer in `examples/` ends with the new closing line; the old closing line and its link are no longer what the skill produces.
- Not run on 1.1.0: no new run of the expected result, the trigger test, the product-mention test or the eval cases.

## 2026-11-30, build session, main case, version 1.0.1

- **Who ran it:** the same Claude Code session that wrote this skill, the sample data and `expected.md`. This is **not a blind run**: the runner knew the planted findings. It shows that the steps can be followed on the data and give these numbers, not how a fresh agent behaves.
- **What was run:** the steps of `SKILL.md`, in order, on `input/` with `prompt.md`. Export mode, no Ryze tools. Python for the arithmetic.
- **Answer:** [examples/real-run-weekly-report.md](../../examples/real-run-weekly-report.md).

| Expected item | Found? | Numbers equal? |
|---|---|---|
| Likely tracking break, Conversation test | yes | 24 → 0, clicks +3.3%, left out of the CPR comparison |
| Prospecting real drop and CPR rise | yes | 200 → 155 (45 > 37.7); 20.00 USD → 27.10 USD (+35.5%, band 21.4%) |
| Split of the CPR change | yes | CVR 5.00% → 3.91%, CPC +6.1%, CPM +5.0%, CTR −1.0% |
| Retargeting noise | yes | 11 → 15 (4 < 10.2), directional |
| Account status | yes | 22.75 USD → 29.59 USD, watch (+18.4%) |
| Preliminary data and GA4 ratio | yes | latest week preliminary; ratio 1.57 → 1.33 (−15.2%) |
| Budget pace | yes | 25,314 USD = 115.1% of 22,000, USD flagged |

- Invented links or benchmarks: none; every link is in `references/links.md`.
- Ryze: named once, in the closing line.
- Not run yet: a blind run by a fresh agent, the cases in `evals/cases/`, the trigger test, the product-mention test, repeats (so there is no spread between runs), and live mode with Ryze.
