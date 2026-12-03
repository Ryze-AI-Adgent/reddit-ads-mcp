# Allowed links

Checked: 2026-11-30 (each page opened with HTTP 200; the help pages were read and their titles match the topic). Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the Reddit Ads help center, search for attribution"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Reddit Ads dashboard: columns, breakdowns, date comparison, CSV download | https://business.reddithelp.com/articles/Knowledge/the-dashboard | `SKILL.md` Step 2 |
| Event deduplication: conversion ID or session-based, for Pixel plus Conversions API | https://business.reddithelp.com/articles/Knowledge/event-deduplication | `SKILL.md` Step 4D |
| About the Conversions API (deduplication required when both Pixel and Conversions API send) | https://business.reddithelp.com/articles/Knowledge/Conversions-API | `SKILL.md` Step 4D |
| Conversion events Reddit supports (Purchase, Lead, SignUp and others) | https://business.reddithelp.com/articles/Knowledge/supported-conversion-events | `SKILL.md` Step 4D |
| Reddit Events Manager | https://business.reddithelp.com/articles/Knowledge/Events-Manager | `SKILL.md` Step 4D and the test in Step 5 |
| Why third-party reporting differs from Reddit Ads Manager | https://business.reddithelp.com/articles/Knowledge/Third-Party-Reporting-Doesnt-Match-Reddit-Ads-Manager | `SKILL.md` when Reddit and the shop or GA4 disagree |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_reddit_conversion_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_reddit_conversion_check` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_reddit_conversion_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_reddit_conversion_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_reddit_conversion_check` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-reddit-ads-mcp/issues/new?template=wrong-result.yml |
