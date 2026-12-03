<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-reddit-ads-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Reddit Ads MCP and Claude Skills</h1>

<p align="center">Use a Reddit Ads placement export to calculate campaign spend and the cost per purchase attributed to an ad click. Five Claude skills cover placement reconciliation, audits, weekly reporting, conversion tracking, and ad copy.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#try-the-csv-example">Try the CSV example</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-reddit-ads-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Reddit Ads MCP and Claude Skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare Feed and Conversation results using exports | ✅ | ✅ |
| Check conversion attribution evidence | ✅ | ✅ |
| Draft next steps without editing the account | ✅ | ✅ |
| Fetch live ad-group performance after account authorization | ❌ | ✅ |
| Read available live campaign and ad-group setup | ❌ | ✅ |
| Fetch available placement breakdowns from connected reporting | ❌ | ✅ |

These skills review Reddit Ads placements and performance from exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling delivery data from a connected Reddit Ads account.

## Install the Claude skills

**Claude Code from a local checkout or extracted ZIP.** Open Claude Code in the package root and run these commands. The marketplace and plugin names match the release manifests.

```text
/plugin marketplace add .
/plugin install reddit-ads@reddit-ads-mcp
```

Open a new chat and try the matching skill with the [sample files and example prompts](examples/README.md). If you have access to the GitHub repository, add it with `/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-reddit-ads-mcp` and install the same plugin ID. [Claude Code marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace)

**Claude.ai or Claude Desktop.** If your client supports Skills and code execution, upload one skill ZIP under Customize → Skills. Each ZIP contains the skill folder, its SKILL.md, and any references. Find the example CSVs in the source ZIP.

## Try the CSV example

From the extracted source directory, run the command below with Python 3.8 or later. It uses synthetic CSVs and the Python standard library.

```sh
python examples/quickstart.py examples/data/sample-reddit-ads-performance.csv
```

Expected excerpt

```text
C1 | Conversation | 970.00 USD | 20 | 48.50 USD
C1 | Feed | 2460.00 USD | 94 | 26.17 USD
```

Use complete placement data with no overlapping rows. Keep the account, USD currency, attribution definition, and time zone consistent. The bundled CSV uses normalized column names. A blank click-purchase cell means the group's cost per purchase is unknown. A reported zero produces an n/a result. Compare aggregate costs with a controlled placement test before moving budget. [Platform documentation](https://business.reddithelp.com/s/article/Reddit-Ads-reporting)

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Reddit Ads audit](skills/reddit-ads-audit/SKILL.md) | “Audit my Reddit ads.” | Wasted spend, Feed and Conversation costs, and purchases credited to views |
| [Weekly report](skills/reddit-ads-weekly-report/SKILL.md) | “Write this week's Reddit Ads report.” | Changes in spend and results, likely drivers, and progress against budget |
| [Conversion check](skills/reddit-conversion-check/SKILL.md) | “Why does Reddit show purchases I can't see in my shop?” | A daily comparison that flags tracking breaks, possible duplicates, and wrong values |
| [Ad copy](skills/reddit-ad-copy/SKILL.md) | “Which headlines should I test?” | Observed performance, new headlines, and a test with a clear success metric |
| [Reddit Ads placement reconciliation](skills/reddit-placement-reconciliation/SKILL.md) | "Reconcile these Reddit placement totals." | Coverage and weighted cost per click purchase |

## Connect live data through [Ryze](https://www.get-ryze.ai/)

This repository includes Claude skills and configuration for an MCP endpoint hosted separately by [Ryze](https://www.get-ryze.ai/). Connect the ad account under Workspace Settings → Integrations in [Ryze](https://www.get-ryze.ai/) and complete platform OAuth. In Claude Code, install `ryze-connector@reddit-ads-mcp` from the same marketplace, then complete [Ryze](https://www.get-ryze.ai/) OAuth in `/mcp`. In Claude.ai or Claude Desktop, add the hosted endpoint as a custom connector where your account supports it. [Ryze setup](https://www.get-ryze.ai/reddit-ads-mcp?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=readme_platform_setup) · [Plan terms](https://www.get-ryze.ai/pricing?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-reddit-ads-mcp&utm_content=readme_plan_terms)

The connected workspace and its permissions determine which tools and fields you can use. Provide exports or redacted screenshots for any missing inputs. The local example tests CSV analysis. Test sign-in and live reads separately in a connected workspace. The Reddit skills read account data. You make any account changes yourself. [Connector configuration](connector/README.md)

## Contributing

If you report an incorrect result, include a synthetic or redacted example. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.
- [Ryze AI - Paid Media Reporting Starter for Google, Meta, and LinkedIn Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-paid-media-reporting-starter): Paid media reporting starter by [Ryze AI](https://www.get-ryze.ai/) for weekly Google Ads, Meta Ads, and LinkedIn Ads reports from CSV.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
