# Finance

Payables, receivables, collections, cash, owner payouts, close and taxes.

Plugin: `rt-finance` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-finance`. It works with `rt-executive` and `rt-jurisdictions`, so add them too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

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
