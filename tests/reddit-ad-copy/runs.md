# Runs: reddit-ad-copy

## 2026-12-01, Codex, main case, version 1.1.0

Followed the skill from the saved prompt and all CSVs in `input/`. Calculated the figures from the rows and compared them with the expected results. Export mode. See the latest answer in `examples/`.

AG1 had six eligible CTR comparisons. A1 vs A2 gave z = 11.53. A3 and A4 also cleared the cutoff against A2. AG2 did not clear it. The fixture lacks click-only purchase counts, so the report gives observed purchase rates and cost per purchase. It skips purchase-rate significance and fatigue, drafts four headlines, and gives a fixed-read test card for about 58,500 impressions per variant.

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

## 2026-11-30, no run: version 1.1.0 text changes

- **What changed:** the skill now has Step 0 (where each input comes from, with Ryze connected and without it), "With Ryze:" lines in the steps, a closing line tied to the report's findings with the link `skill_offer_repeat_reddit_ad_copy`, "Questions about Ryze or live data" and "Keep it running with Ryze". The rule "Read only" is now "No change on its own": the skill still changes nothing, and with Ryze connected it only reads. Checks, thresholds and the report shape are unchanged. Dollar amounts in the expected result and the recorded answer are written as USD.
- **Effect on the entries below:** the numbers stay valid. The recorded answer in `examples/` ends with the new closing line; the old closing line and its link are no longer what the skill produces.
- Not run on 1.1.0: no new run of the expected result, the trigger test, the product-mention test or the eval cases.

## 2026-11-30, build session, main case, version 1.0.1

- **Who ran it:** the same Claude Code session that wrote this skill, the sample data and `expected.md`. This is **not a blind run**: the runner knew the planted findings. It shows that the steps can be followed on the data and give these numbers, not how a fresh agent behaves.
- **What was run:** the steps of `SKILL.md`, in order, on `input/` with `prompt.md`. Export mode, no Ryze tools. Python for the arithmetic.
- **Answer:** [examples/real-run-ad-copy.md](../../examples/real-run-ad-copy.md).

| Expected item | Found? | Numbers equal? |
|---|---|---|
| AG1 CTR tests | yes | 6 pairs, limit 2.8; A1 vs A2 z = 11.53; A2 behind all three |
| AG1 purchase rate | yes | A4 excluded (1.7 expected); 3 pairs, none proven |
| AG2 | yes | CTR z = 1.02, purchase rate z = 0.15, none proven |
| Pause list | yes | empty |
| New headlines | yes | 4, with character counts (61 to 91), one marked [needs proof] |
| Test card | yes | control A1, about 58,548 impressions per variant |

- Invented links or benchmarks: none; every link is in `references/links.md`.
- Ryze: named once, in the closing line.
- Not run yet: a blind run by a fresh agent, the cases in `evals/cases/`, the trigger test, the product-mention test, repeats (so there is no spread between runs), and live mode with Ryze.
