# Property Management

Leasing, tenants, inspections, maintenance, condominium administration and market listing collection.

Plugin: `rt-property-management` · Status: draft. The leasing, tenant, inspection, maintenance and condominium skills have references for Brazil (Portuguese), the United States and Europe (English); the market data skills are process only. Review by a qualified professional is pending.

## Install

Run inside Claude Code, from the marketplace in this repository.

```
/plugin marketplace add diegomarcello/claude-rental-team
/plugin install rt-property-management@claude-rental-team
```

## Calculations and setup questions

Brazil script: rent adjustment and termination fine (`lease-administration`). `lease-administration`, `move-inspections` and `tenant-screening` ask for company decisions and their missing template when used.

## Market data collection

Collects listings from auction and real estate agency websites into `private/market-data/` (SQLite), with an optional copy to MongoDB or Supabase. `market-data-setup` defines sources, `market-data-collect` runs and searches, `market-data-schedule` makes it a recurring local task in Claude Cowork, Claude Code or the system scheduler.

Fixed safeguards: only sources approved by a person after reading the site's terms; robots.txt obeyed; at least 2 seconds between requests; honest identification; no logins, cookies or CAPTCHA solving; the source stops when the site refuses; no free description fields.

Personal data removal covers only these formats: CPF (formatted or 11 digits), formatted CNPJ, formatted US social security numbers, e-mail addresses and Brazilian phones with the area code in parentheses. Names, other phone formats (including United States and European ones), unformatted CNPJ and European identity numbers are not detected.

A page the rules cannot read keeps up to 20,000 characters of its text in `private/market-data/pending/`, which can name people, until the listing is completed. `purge` does not delete these files.

| Component | Tested |
|---|---|
| Collection and SQLite | Simulated sites, and one public practice site over the internet |
| MongoDB | A temporary local server (8.0.4) |
| Supabase | Only a simulation of the documented request |
| Real auction or agency sites | Not tested |
| Scheduled tasks in Claude Cowork or Claude Code | Not tested |

Limits: pages that need JavaScript are not read by the script (the skill describes browser collection with import); HTML selectors are a small subset; a changed site needs new rules.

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
- `market-data-setup`
- `market-data-collect`
- `market-data-schedule`

## Commands

- `/rt-screen-tenant`
- `/rt-rent-adjustment`
- `/rt-inspection`
- `/rt-market-collect`
