# Finance

Payables, receivables, collections, cash, owner payouts, close and taxes.

Plugin: `rt-finance` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In Claude Code in a terminal, from the marketplace in [this repository](https://github.com/diegomarcello/claude-rental-team):

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
/plugin install rt-finance@claude-rental-team
```

For VS Code, the desktop app, Cowork, claude.ai or the web, where the steps differ, see the [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Calculations and setup questions

Brazil scripts (need `python3` 3.12 or newer): late charges (`accounts-receivable`) and owner payout (`owner-payouts`). `collections` and `accounts-receivable` ask for the collections ladder and their missing template when used.

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-ap-ar-controller`
- `rt-collections-specialist`
- `rt-treasury-forecaster`
- `rt-owner-accounting-tax`

## Skills

- `router-finance`
- `accounts-payable`
- `accounts-receivable`
- `cash-flow-forecast`
- `collections`
- `financial-close`
- `owner-payouts`
- `tax-planning`

## Commands

- `/rt-owner-payout`
- `/rt-cash-flow`
