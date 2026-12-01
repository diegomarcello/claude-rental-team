# Sales

Proposals, negotiation, financing, closing and commissions.

Plugin: `rt-sales` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-sales`. It works with `rt-executive` and `rt-jurisdictions`, so add them too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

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
