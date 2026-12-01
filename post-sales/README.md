# Post Sales

Handover, warranty, complaints and customer retention.

Plugin: `rt-post-sales` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

In Claude Code in a terminal, from the marketplace in [this repository](https://github.com/diegomarcello/claude-rental-team):

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
/plugin install rt-post-sales@claude-rental-team
```

For VS Code, the desktop app, Cowork, claude.ai or the web, where the steps differ, see the [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Messages in volume

Retention messages sent to many people go through the content library of `rt-marketing`, when installed.

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-handover-coordinator`
- `rt-warranty-engineer`
- `rt-ombuds-retention`

## Skills

- `router-post-sales`
- `complaint-resolution`
- `customer-retention`
- `property-handover`
- `warranty-claims`

## Commands

- None. Use the router or the agents.
