# Property Management

Leasing, tenants, inspections, maintenance and condominium administration.

Plugin: `rt-property-management` · Status: draft. Each skill has references for Brazil (Portuguese), the United States and Europe (English). Review by a qualified professional is pending.

## Install

Run inside Claude Code, from the marketplace in this repository.

```
/plugin marketplace add diegomarcello/claude-rental-team
/plugin install rt-property-management@claude-rental-team
```

## Calculations and setup questions

Brazil script: rent adjustment and termination fine (`lease-administration`). `lease-administration`, `move-inspections` and `tenant-screening` ask for company decisions and their missing template when used.

## Company documents

When `rt-knowledge` is configured, the skills consult the company's documents. They never override the law in a reference or a confirmed company decision.

## Agents

- `rt-tenant-underwriter`
- `rt-lease-admin`
- `rt-inspection-specialist`
- `rt-maintenance-dispatcher`

## Skills

- `router-property-management`
- `condo-administration`
- `lease-administration`
- `maintenance-requests`
- `move-inspections`
- `tenant-screening`

## Commands

- `/rt-screen-tenant`
- `/rt-rent-adjustment`
- `/rt-inspection`
