# Sales

Proposals, negotiation, financing, closing and commissions.

Plugin: `rt-sales` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

Run inside Claude Code, from the marketplace in this repository.

```
/plugin marketplace add diegomarcello/claude-rental-team
/plugin install rt-sales@claude-rental-team
```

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
