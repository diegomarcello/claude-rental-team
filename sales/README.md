# Sales

Proposals, negotiation, financing, closing and commissions.

Plugin: `rt-sales` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In Claude Code in a terminal, from the marketplace in [this repository](https://github.com/diegomarcello/claude-rental-team):

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
/plugin install rt-sales@claude-rental-team
```

For VS Code, the desktop app, Cowork, claude.ai or the web, where the steps differ, see the [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Calculations

Brazil script (needs `python3` 3.12 or newer): SAC and Price financing simulation (`financing-simulation`).

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-offer-negotiator`
- `rt-mortgage-simulator`
- `rt-closing-coordinator`

## Skills

- `router-sales`
- `closing-checklist`
- `commission-calculation`
- `financing-simulation`
- `proposal-negotiation`

## Commands

- `/rt-financing-simulation`
- `/rt-closing-checklist`
- `/rt-commission`
