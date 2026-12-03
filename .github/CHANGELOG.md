# Changelog

## [1.2.0] - 2026-12-02

- Add a tested local CSV quickstart and terminal preview. Clarify local install, hosted OAuth, and prerequisites.
- Add the standalone reddit-placement-reconciliation skill.

All notable changes to this repository. Each GitHub release reuses the text of its entry.

## [1.1.0] - 2026-12-01

- Add a short data table, a follow-up line, and read-only scheduling steps to all four skills. The skills read connected Reddit Ads data and, where needed, GA4 or Shopify. Changes stay with the user.
- Clarify which fields to request when a live report is incomplete. Keep missing days separate from zeros in the conversion check.
- Check headline CTR against a fixed test cutoff. Treat purchase rates as descriptive when attribution is unclear. Use a fixed test read and a randomized split where available.
- Compare weekly results within matching scopes. Treat changes in return on ad spend as observed unless there is enough order-value data to estimate uncertainty.
- Refresh the four sample answers from new export runs and record the results.
- Simplify the README, add a workflow animation and a demo placeholder, and list the related Ryze AI repositories.
- Keep the sample GA4 file as `ga4-reddit-weekly.csv` and write money amounts in USD.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- reddit-ads-audit: Audits Reddit Ads spend, placements and view-through purchases from your exports and ranks what to test or pause. Read only.
- reddit-ads-weekly-report: Writes a weekly Reddit Ads client report: real or noise, why cost per result moved, target status and budget pace. Read only.
- reddit-conversion-check: Checks Reddit Pixel and Conversions API conversions against real orders day by day: breaks, double counting, wrong values. Read only.
- reddit-ad-copy: Finds which Reddit ad headlines really work and writes post-style headlines with a test card. Read only.

### Added
- `reddit-ads-weekly-report` skill: a nine-block weekly or monthly report from a Reddit Ads export, with a real-or-noise test for every change, the split of cost per result into auction, click rate and conversion rate, status against target, budget pace and likely tracking breaks per campaign.
- `reddit-conversion-check` skill: compares Reddit conversions (click-through and view-through apart) with real orders and GA4 by day; finds breaks, double counting from the Pixel and the Conversions API without a shared conversion ID, values sent in cents, and the spend bidding on a wrong number.
- `reddit-ad-copy` skill: tests headline differences for noise (z-test with stricter limits for many pairs), writes headlines in the voice of a Reddit post and fills a test card.
- `reddit-ads-audit`: a settings check (objective, deduplication, Events Manager, brand safety) with pass, fail or unknown answers, and the API note on `HOUR` breakdowns.
- Sample exports, an example run, the expected result with a script that recomputes it, and eval cases for each new skill. `NOTICE` with third-party credits.

### Changed
- The Claude Code plugin is now called `reddit-ads` (it holds four skills): `/plugin install reddit-ads@reddit-ads-mcp`.
- README rewritten: shorter, one install section for Claude Code and Claude.ai.
- Without the current daily budget and actual daily spend, the skill gives no numeric trim or raise, only the check to run.
- A connector access error is reported in one line, without a link; Ryze is named in at most two places (more than two downloads, or the closing line).
- The answer follows a fixed shape (decision, scorecard, actions, checks, missing data).
- One term for clicks: "destination clicks", as in the export. Duplicate rule text merged; the general budget block replaced by one budget rule.
- Reddit help links moved to their current `/articles/Knowledge/` addresses and rechecked.
- Bad-example repositories for the validator are now written by `.github/fixtures/make_fixtures.py` in CI instead of being stored as files.

### Fixed
- Spend and period totals restored in the example run, the expected result and the run log.
- `ryze-connector` plugin description text; added its repository link.

## [1.0.0] - 2026-11-28

Short description for the Claude.ai archive: Audits Reddit Ads spend, placements and view-through purchases from your exports and ranks what to test or pause. Read only.

### Added
- The `reddit-ads-audit` skill: compares two matched periods of Reddit Ads, separates purchases credited to clicks and to views, compares Feed and Conversation placements, flags click-rate drops, landing-page losses and ad groups that spend with no purchases, and ranks the actions by the spend involved.
- Every threshold is labelled a rule of thumb; budget steps are capped at 10% for a first change.
- Sample export, the expected result and a script that recomputes every number in `tests/`.
- The skill offers the Ryze AI connector at most once per conversation, and only when the user would otherwise download more than two reports or when the audit is worth repeating.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector, so Claude reads Reddit Ads without exports.
