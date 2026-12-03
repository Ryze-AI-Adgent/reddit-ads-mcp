# Ryze AI connector

This Claude Code plugin registers the hosted Ryze MCP server as `ryze`. The server address is `https://connector.get-ryze.ai/mcp`.

Connect Reddit Ads in Ryze to read campaign performance and spend from the Reddit Businesses you can access. One connection can cover up to 20 Ryze workspaces. Ryze supports 50+ integrations, including Google Ads, Meta Ads, GA4, and Shopify. The tools available depend on which platforms and workspaces you connect.

## Set up the connector

After adding this repository's marketplace, run the following command at the Claude Code prompt.

```
/plugin install ryze-connector@reddit-ads-mcp
```

In Claude.ai or Claude Desktop, go to **Settings → Connectors → Add custom connector** and use the same URL. See the [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=connector_readme_claude).

Start a new chat after connecting. If tools for a newly connected platform do not appear, re-add the connector and start a new chat.

For your own scripts, create an API key in Ryze under **Workspace Settings → Profile → API keys**. Send it in the `Authorization` header as a bearer token.

## Permissions

**No change on its own.** These skills use read tools and give you steps for changes in Reddit Ads. Set write and delete tools to **Needs approval**. Disconnect the connector to remove access to the selected workspaces. [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=connector_readme_permissions)

To remove the plugin: `/plugin uninstall ryze-connector@reddit-ads-mcp`.
