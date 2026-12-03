# claude-rental-team

Rental company team for Brazil, the US and Europe designed for Claude.

Agents, skills, commands and templates to run a real estate company: buying, appraisal, sales, renovation and property management, plus the supporting departments.

> **Status: draft (v0.8.0).** Skills carry reference content for Brazil, the United States and Europe, pending professional review. A Brazil leasing pilot adds draft templates and four calculation scripts. Many templates are still headings only. Read [CONTENT-REVIEW.md](CONTENT-REVIEW.md) before use. Nothing here is legal, tax or valuation advice.

## What it covers

| Area | What you get | Where |
|---|---|---|
| Department work | A process per task, with country rules, approval gates and handoffs | The department plugins |
| Company setup | Questions for the decisions the skills depend on, recorded only when a named person confirms | [executive](executive/) |
| Company documents | Optional: legal practices, templates and policies indexed in ChromaDB or Pinecone, and consulted by the other skills | [knowledge](knowledge/) |
| Marketing content | Brand profile, versions, checks, approval, publication records and maintenance | [marketing](marketing/) |
| External marketing tools | Optional: Meta, Google Analytics, Google Ads and others, with a permission per tool (read by default) | [marketing](marketing/) |
| Market data | Optional: listings from auction and agency sites in a local, MongoDB or Supabase database, run on demand or on a schedule | [property-management](property-management/) |
| Calculations | Late charges, owner payout, rent adjustment and fine, SAC and Price simulation (Brazil) | finance, property-management, sales |

## Install

> **Costs.** Using Claude and these plugins consumes your plan and can create charges. Before the first use, [set a spending limit](INSTALLATION.md#costs-and-spending-limit): plan usage only, or a monthly cap such as US$20.

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Click **Add**, **Add marketplace**, **Add from a repository**.
3. Enter `diegomarcello/claude-rental-team`.
4. Add `rt-executive`, `rt-jurisdictions` and the departments you use.

Do not type `/plugin` in a chat. See [INSTALLATION.md](INSTALLATION.md) for [what works in each app](INSTALLATION.md#where-each-part-works), [sharing with other people](INSTALLATION.md#sharing-with-other-people) and [Claude Code](INSTALLATION.md#claude-code).

## First use

1. [Install](INSTALLATION.md) `rt-executive`, `rt-jurisdictions` and the departments you use.
2. Open your company folder in Cowork or Claude Code and run `/rt-executive:company-setup`. It asks for the company context, approval limits, collections ladder, missing leasing templates, company documents, marketing brand, external tools and market listings.

## Requirements

- A paid Claude plan in claude.ai or the desktop app, or Claude Code with Git.
- `python3` 3.12 or newer for the setup reminder, the calculations, the knowledge base, the marketing tools and the market data collector. The scripts refuse older versions. Collecting market listings needs 3.14.5 or newer, or 3.13.14 or a later 3.13.
- Optional: `chromadb` or a Pinecone account, an embedding service, `pypdf` for PDF files, accounts of the marketing tools you connect, and `pymongo` or a Supabase project for the market data copy.

## Departments

17 plugins, 42 agents, 88 skills, 24 commands.

| Folder | Scope | Agents | Skills | Commands |
|---|---|---|---|---|
| [acquisitions](acquisitions/) | Property sourcing, opportunity screening, feasibility and purchase negotiation. | 3 | 4 | 2 |
| [appraisal](appraisal/) | Market, income and cost valuation, and technical property inspection. | 4 | 5 | 2 |
| [crm](crm/) | Pipeline, segmentation, data quality and automated customer journeys. | 2 | 5 | 0 |
| [executive](executive/) | Company setup, direction, KPIs, approval authority and cross-department routing. | 3 | 6 | 1 |
| [finance](finance/) | Payables, receivables, collections, cash, owner payouts, close and taxes. | 4 | 8 | 2 |
| [human-resources](human-resources/) | Recruiting, onboarding, performance and compensation. | 1 | 4 | 0 |
| [knowledge](knowledge/) | Company documents indexed in a vector database (ChromaDB or Pinecone). | 0 | 4 | 0 |
| [legal](legal/) | Title due diligence, contracts, tenancy law, disputes, privacy and anti-money-laundering. | 5 | 6 | 4 |
| [marketing](marketing/) | Campaigns, listings, content library and maintenance, paid media and lead generation. | 3 | 10 | 2 |
| [post-sales](post-sales/) | Handover, warranty, complaints and customer retention. | 3 | 5 | 0 |
| [pre-sales](pre-sales/) | Lead qualification, visit scheduling and follow-up before the sales stage. | 2 | 4 | 1 |
| [procurement](procurement/) | Suppliers, contractors and quote comparison. | 1 | 3 | 1 |
| [property-management](property-management/) | Leasing, tenants, inspections, maintenance, condominium administration and market listing collection. | 4 | 9 | 4 |
| [renovation](renovation/) | Scope, budget, schedule and quality control of renovation works. | 3 | 5 | 2 |
| [sales](sales/) | Proposals, negotiation, financing, closing and commissions. | 3 | 5 | 3 |
| [technology-data](technology-data/) | Systems integration, business intelligence and information security. | 1 | 4 | 0 |
| [jurisdictions](jurisdictions/) | Brazil, United States and Europe rules | 0 | 1 | 0 |

## Layout

```
.claude-plugin/marketplace.json   plugin registry
<department>/
  .claude-plugin/plugin.json
  agents/rt-*.md
  commands/rt-*.md
  skills/<skill>/SKILL.md, references/, assets/, scripts/
  scripts/                        tools shared by a plugin's skills (knowledge, marketing, property-management)
  hooks/                          session start reminder (executive)
jurisdictions/                    shared country rules
orchestration/                    cross-department workflows
standards/                        company standards
templates/                        models for new files
docs/                             documentation site (Portuguese)
tests/                            automated tests
```

## Development

```bash
python3 docs/build.py
python3 -m unittest discover -s tests
claude plugin validate <folder>
```

Use Python 3.12 or newer. The collection tests need 3.14.5 or newer, or 3.13.14 or a later 3.13, and are skipped otherwise. ChromaDB tests are skipped unless `chromadb` is installed.

GitHub Actions ([ci.yml](.github/workflows/ci.yml)) runs on pull requests, on pushes to `main` and on demand:

| Job | Checks |
|---|---|
| Lint and repository checks | Syntax errors and likely bugs (Ruff); no private data or keys in git |
| Tests | Python 3.12 to 3.15 on Linux and macOS, including that the site is up to date |
| Refuses Python | Every script stops on 3.9 and 3.11 |
| Tests with ChromaDB | The tests that need the optional packages |
| Validate and install plugins | Each plugin is validated and installed, and its scripts start |

## Documentation

- [Site and user guide (Portuguese)](docs/README.md)
- [Content review](CONTENT-REVIEW.md)
- [Installation](INSTALLATION.md)
- [Conventions](CONVENTIONS.md)
- [Skill authoring standard](SKILL-AUTHORING-STANDARD.md)
- [Orchestration](orchestration/ORCHESTRATION.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)
- [Changelog](CHANGELOG.md)

## License

See [LICENSE](LICENSE) (GPL v2).
