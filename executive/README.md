# Executive

Company direction, KPIs, approval authority and cross-department routing.

Plugin: `rt-executive` · Status: draft. Each business skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-executive`. It works with `rt-jurisdictions`, so add it too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## First use

Not sure where to start? Run `/rt-executive:rt-guide`, or ask what the plugins can do.


Run `/rt-executive:company-setup` in your company project. It asks for the company context, approval limits, collections ladder, missing leasing templates, company documents, marketing brand, external tools and market listings.

A session start hook (`hooks/setup_check.py`, needs `python3` 3.12 or newer and warns on older versions) reminds you once after installation, and then whenever the project's `company-context.md` has pending items. It reads only the `Setup status` table.

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-strategy-planner`
- `rt-kpi-auditor`
- `rt-governance-gatekeeper`

## Skills

- `router-executive`
- `approval-gates`
- `company-kpis`
- `company-setup`
- `strategic-planning`
- `plugin-guide`

## Commands

- `/rt-guide`: explains the whole library, recommends a skill or command for a task and shows what is installed and what setup is pending. Changes nothing.
