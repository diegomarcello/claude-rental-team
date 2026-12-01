# Appraisal

Market, income and cost valuation, and technical property inspection.

Plugin: `rt-appraisal` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In Claude Code in a terminal, from the marketplace in [this repository](https://github.com/diegomarcello/claude-rental-team):

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
/plugin install rt-appraisal@claude-rental-team
```

For VS Code, the desktop app, Cowork, claude.ai or the web, where the steps differ, see the [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-cma-valuer`
- `rt-income-valuer`
- `rt-cost-valuer`
- `rt-building-inspector`

## Skills

- `router-appraisal`
- `comparative-market-analysis`
- `cost-approach`
- `income-capitalization`
- `technical-inspection`

## Commands

- `/rt-appraise-cma`
- `/rt-appraise-income`
