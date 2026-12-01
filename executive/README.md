# Executive

Company direction, KPIs, approval authority and cross-department routing.

Plugin: `rt-executive` · Status: draft. Each business skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In Claude Code in a terminal, from the marketplace in [this repository](https://github.com/diegomarcello/claude-rental-team):

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
/plugin install rt-executive@claude-rental-team
```

For VS Code, the desktop app, Cowork, claude.ai or the web, where the steps differ, see the [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## First use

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

## Commands

- None. Use the router or the agents.
