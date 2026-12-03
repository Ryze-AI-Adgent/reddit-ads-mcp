# Reddit Ads MCP and Claude skills 1.0.1

## Highlights
- Three new Claude skills for Reddit Ads: `reddit-ads-weekly-report` writes the weekly client report, `reddit-conversion-check` compares Reddit's conversions with your real orders day by day, and `reddit-ad-copy` finds the headlines that really work and writes new ones in a Reddit voice.
- `reddit-ads-audit` now checks the settings behind the numbers: campaign objective, Pixel and Conversions API deduplication, Events Manager and brand safety.
- A shorter README with one install section for Claude Code and Claude.ai.

## Fixes
- Without daily budgets, the audit gives no numeric budget change, only the check to run.
- Plugin icon added for Claude Code.

## Upgrade notes
- The Claude Code plugin is now called `reddit-ads`. Run `/plugin marketplace update reddit-ads-mcp`, then `/plugin install reddit-ads@reddit-ads-mcp`. You can remove the old `reddit-ads-audit` plugin.
- Claude.ai: upload the four skill archives attached to this release.

The three new skills were run once on the sample data by the session that wrote them; the audit's recorded run is from 1.0.0. Full list of changes: [CHANGELOG.md](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-reddit-ads-mcp/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=release_notes_1_0_1) and Claude reads your Reddit Ads itself, with no exports.
