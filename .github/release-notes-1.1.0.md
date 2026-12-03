# Reddit Ads MCP and Claude skills 1.1.0

## Highlights

- Each skill has a short guide to pulling data through Ryze or working from exports. Use read-only scheduled checks where the connector is available.
- **No change on its own.** The skills read data and give you steps for any change in Reddit Ads.
- The reports handle incomplete tracking data and distinguish observed differences from test results.
- Four new export runs are available in `examples/`. The README shows both audit workflows.

## Upgrade

- Claude Code plugin: `/plugin marketplace update reddit-ads-mcp`, then `claude plugin update reddit-ads@reddit-ads-mcp`.
- `npx skills`: run `npx skills update`.
- Gemini CLI: `gemini extensions update reddit-ads-mcp`.
- Claude.ai: upload the new `reddit-ads-audit.zip`, `reddit-ads-weekly-report.zip`, `reddit-conversion-check.zip` and `reddit-ad-copy.zip` attached to this release.
- If you connect Ryze in Claude, keep tool approval on and set Ryze write and delete tools to Needs approval.

See the [changelog](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-reddit-ads-mcp/blob/main/.github/CHANGELOG.md) for all changes.

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=release_notes_1_1_0) and Claude reads your Reddit Ads itself, with no exports.
