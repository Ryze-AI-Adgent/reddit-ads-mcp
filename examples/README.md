# Examples

The four examples use synthetic data for a fictional keyboard shop. Codex followed each skill in export mode. The run logs record what matched the expected results.

| Skill | Question | Data | Answer |
|---|---|---|---|
| [`reddit-ads-audit`](../skills/reddit-ads-audit/SKILL.md) | Audit two 14-day periods against a 40 USD target | [sample-reddit-ads-performance.csv](data/sample-reddit-ads-performance.csv): five ad groups, Feed and Conversation, four weeks, click and view purchases apart | [real-run.md](real-run.md): four findings, 940 USD of spend on rows with actions |
| [`reddit-ads-weekly-report`](../skills/reddit-ads-weekly-report/SKILL.md) | Weekly client report, 9 to 15 Nov 2026 against the week before | [reddit-campaigns-weekly.csv](data/reddit-campaigns-weekly.csv), [ga4-reddit-weekly.csv](data/ga4-reddit-weekly.csv) | [real-run-weekly-report.md](real-run-weekly-report.md): one likely tracking break, one real drop explained, budget pace at 115% |
| [`reddit-conversion-check`](../skills/reddit-conversion-check/SKILL.md) | Do Reddit purchases match the shop? | [shop-orders-daily.csv](data/shop-orders-daily.csv), [reddit-conversions-daily.csv](data/reddit-conversions-daily.csv), [ga4-purchases-daily.csv](data/ga4-purchases-daily.csv), [reddit-adgroup-spend-daily.csv](data/reddit-adgroup-spend-daily.csv) | [real-run-conversion-check.md](real-run-conversion-check.md): a 3-day break, double counting since 5 Nov, values 100× too high |
| [`reddit-ad-copy`](../skills/reddit-ad-copy/SKILL.md) | Which headlines work, and what to test next | [reddit-ads-30d.csv](data/reddit-ads-30d.csv) | [real-run-ad-copy.md](real-run-ad-copy.md): observed CTR gap (z = 11.53), four drafts, and a test card |

See the [test guide](../tests/README.md) for the prompts, expected figures, and earlier runs.
