# Property Management

Leasing, tenants, inspections, maintenance, condominium administration and market listing collection.

Plugin: `rt-property-management` · Status: draft. The leasing, tenant, inspection, maintenance and condominium skills have references for Brazil (Portuguese), the United States and Europe (English); the market data skills are process only. Review by a qualified professional is pending.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-property-management`. It works with `rt-executive` and `rt-jurisdictions`, so add them too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Calculations and setup questions

Brazil script (needs `python3` 3.12 or newer): rent adjustment and termination fine (`lease-administration`). `lease-administration`, `move-inspections` and `tenant-screening` ask for company decisions and their missing template when used.

## Market data collection

Collects listings from auction and real estate agency websites into `private/market-data/` (SQLite), with an optional copy to MongoDB or Supabase. `market-data-setup` defines sources, `market-data-collect` runs and searches, `market-data-schedule` makes it a recurring local task in Claude Cowork, Claude Code or the system scheduler.

Fixed safeguards: only sources approved by a person after reading the site's terms are collected; robots.txt obeyed; at least 2 seconds between requests (5 by default); honest identification; no logins, cookies or CAPTCHA solving; the source stops when the site refuses; no free description fields. The one exception to approval is `test`, which reads a single page to write the rules and stores no listing.

**Python version.** Collecting needs Python 3.14.5 or newer, or 3.13.14 or a later 3.13: the robots.txt reader of earlier versions ignores some rules. On them `test`, `approve` and `run` stop with a message; searching, importing and sending the data work from Python 3.12.

Site owners see the User-Agent `claude-rental-team-collector/<version>`, followed by the contact if the company set one. A robots.txt group for `claude-rental-team-collector` applies to it, and a whole-number `Crawl-delay` can lengthen the pause.

Approvals are kept in the user's home folder, tied to the path of the project: moving or renaming the folder, or changing a source's address, rules or terms, requires new approval.

Personal data removal covers only these formats: CPF (formatted or 11 digits), formatted CNPJ, formatted US social security numbers, e-mail addresses and Brazilian phones with the area code in parentheses. Names, other phone formats (including United States and European ones), unformatted CNPJ and European identity numbers are not detected.

A page the rules cannot read keeps up to 20,000 characters of its text in `private/market-data/pending/`, which can name people, until the listing is completed. `purge` does not delete these files.

| Component | Tested |
|---|---|
| Collection and SQLite | Simulated sites, and one public practice site over the internet |
| MongoDB | A temporary local server (8.0.4) |
| Supabase | Only a simulation of the documented request |
| Real auction or agency sites | Not tested |
| Scheduled tasks in Claude Cowork or Claude Code | Not tested |

Limits: pages that need JavaScript are not read by the script (the skill describes browser collection with import); only HTML and XML pages up to 3 MB, with at most 5 redirects, on the host of the source (`www.` ignored); at most 500 list pages and 500 listings per source in a run (50 by default); HTML selectors are a small subset; a changed site needs new rules.

Source keys, storage options and search filters are described in `market-data-setup` and `market-data-collect`.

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
