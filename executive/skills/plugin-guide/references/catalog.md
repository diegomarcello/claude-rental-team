# Catalog

One row per plugin. Skills are called as `plugin:skill` (for example `rt-finance:collections`). Commands are started by a person. Each department also has a router skill (`router-<department>`) that picks the right skill.

## Start here

| Plugin | Use it for | Skills | Commands |
|---|---|---|---|
| `rt-executive` | Company setup, direction, KPIs, approval limits, this guide | `company-setup`, `approval-gates`, `company-kpis`, `strategic-planning`, `plugin-guide` | `rt-guide` |
| `rt-jurisdictions` | Brazil, United States and Europe rules used by every department | `jurisdiction-lookup` | |

## Buy, value and renovate

| Plugin | Use it for | Skills | Commands |
|---|---|---|---|
| `rt-acquisitions` | Screen an opportunity, model returns, structure the offer | `opportunity-screening`, `deal-feasibility`, `purchase-negotiation` | `rt-screen-deal`, `rt-feasibility` |
| `rt-appraisal` | Estimate value by comparables, income or cost; inspect the property | `comparative-market-analysis`, `income-capitalization`, `cost-approach`, `technical-inspection` | `rt-appraise-cma`, `rt-appraise-income` |
| `rt-legal` | Title checks, contracts, tenancy questions, eviction, privacy and anti-money-laundering | `title-due-diligence`, `contract-drafting-review`, `tenancy-law`, `disputes-eviction`, `privacy-aml` | `rt-due-diligence`, `rt-contract-review`, `rt-eviction`, `rt-kyc-aml` |
| `rt-renovation` | Scope, budget, schedule and quality of works | `scope-of-work`, `renovation-budget`, `works-schedule`, `works-quality-inspection` | `rt-scope-of-work`, `rt-renovation-budget` |
| `rt-procurement` | Vet suppliers and compare quotes | `vendor-management`, `quote-comparison` | `rt-compare-quotes` |

## Market and sell

| Plugin | Use it for | Skills | Commands |
|---|---|---|---|
| `rt-marketing` | Brand, campaigns, listings, social media, paid media, content library, external tools | `brand-setup`, `campaign-planning`, `listing-copywriting`, `social-media`, `seo-paid-media`, `lead-generation`, `content-production`, `content-maintenance`, `tools-setup` | `rt-listing`, `rt-content-review` |
| `rt-pre-sales` | Qualify leads, schedule visits, follow up | `lead-qualification`, `visit-scheduling`, `follow-up-cadence` | `rt-qualify-lead` |
| `rt-sales` | Proposals, financing simulation, closing, commissions | `proposal-negotiation`, `financing-simulation`, `closing-checklist`, `commission-calculation` | `rt-financing-simulation`, `rt-closing-checklist`, `rt-commission` |
| `rt-crm` | Pipeline, segments, data quality, customer journeys | `pipeline-management`, `customer-segmentation`, `crm-data-hygiene`, `journey-automation` | |
| `rt-post-sales` | Handover, warranty, complaints, retention | `property-handover`, `warranty-claims`, `complaint-resolution`, `customer-retention` | |

## Manage rentals and money

| Plugin | Use it for | Skills | Commands |
|---|---|---|---|
| `rt-property-management` | Leases, rent adjustment, tenant screening, inspections, maintenance, condominium, market listing collection | `lease-administration`, `tenant-screening`, `move-inspections`, `maintenance-requests`, `condo-administration`, `market-data-setup`, `market-data-collect`, `market-data-schedule` | `rt-rent-adjustment`, `rt-screen-tenant`, `rt-inspection`, `rt-market-collect` |
| `rt-finance` | Payables, receivables, collections, cash flow, owner payouts, month close, tax planning | `accounts-payable`, `accounts-receivable`, `collections`, `cash-flow-forecast`, `owner-payouts`, `financial-close`, `tax-planning` | `rt-owner-payout`, `rt-cash-flow` |

## Support

| Plugin | Use it for | Skills | Commands |
|---|---|---|---|
| `rt-human-resources` | Recruiting, onboarding, performance and compensation | `recruiting`, `employee-onboarding`, `performance-compensation` | |
| `rt-technology-data` | Systems integration, business intelligence, information security | `systems-integration`, `bi-reporting`, `information-security` | |
| `rt-knowledge` | Company documents in a vector database, searched by the other departments | `knowledge-setup`, `knowledge-ingest`, `knowledge-search` | |

## By task

| I want to | Use |
|---|---|
| Set up the company | `/rt-executive:company-setup` |
| Adjust a rent | `/rt-property-management:rt-rent-adjustment` |
| Chase late rent | `rt-finance:collections` (needs the collections ladder from setup) |
| Pay an owner | `/rt-finance:rt-owner-payout` |
| Screen a tenant | `/rt-property-management:rt-screen-tenant` |
| Write a listing | `/rt-marketing:rt-listing` |
| Simulate a loan | `/rt-sales:rt-financing-simulation` |
| Compute a commission | `/rt-sales:rt-commission` |
| Check a property title | `/rt-legal:rt-due-diligence` |
| Compare contractor quotes | `/rt-procurement:rt-compare-quotes` |
| See what changed in market listings | `/rt-property-management:rt-market-collect` |
| Know which company approval applies | `rt-executive:approval-gates` |
