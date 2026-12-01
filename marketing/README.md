# Marketing

Campaigns, listings, content library and maintenance, paid media and lead generation.

Plugin: `rt-marketing` · Status: draft. The campaign, listing, social media, paid media and lead skills have references for Brazil (Portuguese), the United States and Europe (English); the brand, content and tools skills are process only. Review by a qualified professional is pending.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-marketing`. It works with `rt-executive` and `rt-jurisdictions`, so add them too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Brand and content library

`brand-setup` records the brand profile and rules; `content-production` takes content from draft to approval; `content-maintenance` finds what must be updated or removed. Files are kept in the project's `marketing-content/` folder (needs `python3` 3.12 or newer). Nothing is published or sent by the tool, and its checks are pattern searches that do not replace review. Brand material can be indexed with `rt-knowledge`.

## External tools

`tools-setup` records which external tools are connected and what each may do (`read` by default, `draft` or `publish` by the company's decision).

| Tool | Connection | Levels | Publishing through Claude | Tested |
|---|---|---|---|---|
| Meta Ads | Official MCP server or token | read, draft, publish | Through the official server, if authorized | Check address answers; no account test |
| Google Ads | Official MCP server | read, draft | No | Not tested |
| Google Analytics 4 | Official MCP server or token | read | No | Check address answers; no account test |
| WhatsApp Cloud API | Token | read, publish | No official server confirmed: a person sends | Check address answers; no account test |
| Facebook Page and Instagram | Token | read, publish | No official server confirmed: a person publishes | Check address answers; no account test |
| Google Business Profile | Token, after Google's approval | read, publish | No official server confirmed: a person publishes | Check address answers; no account test |
| Search Console | Token | read | No | Check address answers; no account test |
| `custom-<name>` | Recorded only | read, draft, publish | Depends on the connector | No check |

Keys come only from environment variables. The package has no publishing code: publishing through a tool depends on a connected server that can do it, an approved text, the recorded permission and the user's request. The real limit is the permissions of the key. On macOS with Python from python.org, install its certificates before using `check`.

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-campaign-strategist`
- `rt-listing-copywriter`
- `rt-growth-compliance`

## Skills

- `router-marketing`
- `campaign-planning`
- `lead-generation`
- `listing-copywriting`
- `seo-paid-media`
- `social-media`
- `brand-setup`
- `content-production`
- `content-maintenance`
- `tools-setup`

## Commands

- `/rt-listing`
- `/rt-content-review`
