# Installation

A guide in Portuguese with the same steps is in [docs](docs/README.md).

| Item | Value |
|---|---|
| Repository (public) | https://github.com/diegomarcello/claude-rental-team |
| Marketplace to add | `diegomarcello/claude-rental-team` |
| Marketplace name | `claude-rental-team` |

## Requirements

- A paid Claude plan, in claude.ai or the Claude desktop app. [Claude Code](#claude-code) is the alternative.
- For company files and programs: a project folder for your company, separate from this repository, opened in Cowork or Claude Code.
- `python3` 3.12 or newer, for the programs; they refuse older versions. Collecting market listings needs 3.14.5 or newer, or 3.13.14 or a later 3.13.

## Costs and spending limit

> **Disclaimer.** Using Claude and these plugins consumes your plan's usage and can create charges. This project neither controls nor monitors spending, and instructions given to Claude are not a limit. Whoever uses it is responsible for the charges. Set a limit before the first use.

| Choice | How to set it on Pro or Max | What happens |
|---|---|---|
| Plan only (recommended) | In [Settings, Usage](https://claude.ai/settings/usage), keep **Usage credits** off | Nothing beyond the subscription; at the plan limit you wait for it to reset |
| Monthly cap, such as US$20 | On the same page, turn **Usage credits** on, use **Adjust limit** to set the monthly spend limit and keep auto-reload off | Usage beyond the plan is paid from credits you buy, up to the limit or the balance |

| Situation | What to do |
|---|---|
| Team or Enterprise | An owner sets it in [Organization settings, Usage](https://claude.ai/admin-settings/usage). The limit can be slightly exceeded. Usage credits do not apply to usage-based Enterprise plans |
| Claude Code with `ANTHROPIC_API_KEY` set | Usage can be billed to the API instead of the plan. Check with `/status`; remove the variable to use the plan. API limits are set in [Spend limits](https://platform.claude.com/settings/spend-limits) |
| External services | Embedding services, Pinecone, Supabase, MongoDB and paid ads are charged by their providers. Set a limit in each |

Long tasks, agents, large document ingestion and scheduled collection use more. Screen names follow Anthropic's documentation as read in December 2026.

## Install in claude.ai or the desktop app

1. Open **Customize** in the left sidebar, then **Plugins** (or go to [claude.ai/customize/plugins](https://claude.ai/customize/plugins)).
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `diegomarcello/claude-rental-team`.
4. Add `rt-executive` and `rt-jurisdictions` first, because the other plugins refer to them.
5. Add the departments you use.
6. Start a new conversation and type `/` to see the installed skills.

Do not type `/plugin` or ask Claude to install the repository: neither installs it.

| Plugin | What it covers |
|---|---|
| `rt-executive` | Company direction, KPIs, approval authority and cross-department routing. |
| `rt-jurisdictions` | Brazil, United States and Europe rules used by all departments. |
| `rt-acquisitions` | Property sourcing, opportunity screening, feasibility and purchase negotiation. |
| `rt-appraisal` | Market, income and cost valuation, and technical property inspection. |
| `rt-legal` | Title due diligence, contracts, tenancy law, disputes, privacy and anti-money-laundering. |
| `rt-renovation` | Scope, budget, schedule and quality control of renovation works. |
| `rt-marketing` | Campaigns, listings, content library and maintenance, paid media and lead generation. |
| `rt-pre-sales` | Lead qualification, visit scheduling and follow-up before the sales stage. |
| `rt-sales` | Proposals, negotiation, financing, closing and commissions. |
| `rt-crm` | Pipeline, segmentation, data quality and automated customer journeys. |
| `rt-property-management` | Leasing, tenants, inspections, maintenance, condominium administration and market listing collection. |
| `rt-post-sales` | Handover, warranty, complaints and customer retention. |
| `rt-finance` | Payables, receivables, collections, cash, owner payouts, close and taxes. |
| `rt-procurement` | Suppliers, contractors and quote comparison. |
| `rt-human-resources` | Recruiting, onboarding, performance and compensation. |
| `rt-technology-data` | Systems integration, business intelligence and information security. |
| `rt-knowledge` | Company documents indexed in a vector database and searched by the other departments. |

### Where each part works

| Part | Chat | Cowork |
|---|---|---|
| Skills and commands | Yes | Yes |
| Agents, and the setup reminder | No | Yes, according to Anthropic |
| Company files: setup, content library, market data | No project folder | In the company folder |
| Programs, such as calculations | Not tested | Not tested |

Do not rely on a calculation that the program did not run.

Adding the marketplace on this screen was tested with this repository. The other steps in this guide follow Anthropic's documentation as read in December 2026, except where [CONTENT-REVIEW.md](CONTENT-REVIEW.md) records a test; button names can change.

## Sharing with other people

The repository is public. Another person needs no invitation, GitHub account or access to your Claude account: send them https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md.

| Situation | What to do |
|---|---|
| One person, on their own account | The [steps above](#install-in-claudeai-or-the-desktop-app) |
| Member of a Team or Enterprise organization | The same steps, [if the organization allows it](#team-and-enterprise-members) |
| Owner making the plugins available to the organization | [Distribute to an organization](#distribute-to-an-organization) |
| Team sharing a company repository in Claude Code | [Share through a project](#share-through-a-project-in-claude-code) |

- Each person installs on their own account. Your installation does not reach anyone else.
- Installing shares no company data. `company-context.md`, `private/`, templates and content stay in your project folder. Share them only through a private channel the company chooses.
- API keys, and permissions that send data out, are set up on each computer.

### Team and Enterprise members

Add the marketplace yourself, as in [Install](#install-in-claudeai-or-the-desktop-app). If the options are missing or the repository is refused, ask an organization owner to check:

| Setting | Effect |
|---|---|
| Skills | Must be enabled to use plugins |
| **User-created skills**, on the **Policy** tab | When off, members cannot add marketplaces or upload plugins |
| Marketplace lists in the Claude Code managed settings (`strictKnownMarketplaces`, `blockedMarketplaces`) | Refuse repositories they do not permit |

### Distribute to an organization

For Team and Enterprise plans. It needs an Owner or Primary Owner (on Enterprise, also a custom role that manages the organization's libraries), with Cowork and Skills enabled.

An organization marketplace cannot be synced from a public repository. Make a private copy: create an empty private repository in your GitHub organization (a fork of a public repository stays public), then run:

```bash
git clone -c core.longpaths=true https://github.com/diegomarcello/claude-rental-team.git
cd claude-rental-team
git remote rename origin upstream
git remote add origin https://github.com/YOUR-ORG/claude-rental-team.git
git push -u origin main
```

1. Open **Organization settings**, **Plugins & skills**, then the **Marketplaces** tab.
2. Select **Add** (**Add plugins** in some versions), then **Sync from GitHub**.
3. Connect GitHub and, if asked, install the Claude GitHub App on the private repository.
4. Enter `YOUR-ORG/claude-rental-team`, choose the **Default access** and click **Create**.
5. To change one plugin, use the **Inventory** tab, the menu of its row, then **Default access**.

| Default access | Members |
|---|---|
| **Required** | Have it and cannot turn it off |
| **Installed by default** | Have it and can turn it off |
| **Available to install** | Find it under **Customize**, **Plugins** and add it |
| **Not available** | Do not see it |

Give `rt-executive` and `rt-jurisdictions` to everyone who gets another department.

To deliver a new version, update the private copy and check that the marketplace synced; if not, use **Re-sync** on the **Marketplaces** tab:

```bash
git pull upstream main
git push origin main
```

Without a private repository, an owner can instead upload one `.zip` per plugin folder (**Add**, then **Upload a plugin**) and repeat it for each new version.

## Claude Code

Use it instead of the Customize screen if you work in Claude Code.

### Terminal

```bash
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
claude plugin install rt-executive@claude-rental-team
claude plugin install rt-jurisdictions@claude-rental-team
claude plugin list
```

Install each other department with the same command and its plugin name. Inside a Claude Code terminal session, the equivalents are `/plugin marketplace add` and `/plugin install`.

Use the full address. The short form `diegomarcello/claude-rental-team` can make Claude Code download over SSH, which fails on a computer without a GitHub SSH key. Git is required. To use a local clone, add its folder path instead of the address.

### Other Claude Code apps

| App | How to install |
|---|---|
| VS Code extension | Type `/plugins`, add `https://github.com/diegomarcello/claude-rental-team.git` on the **Marketplaces** tab, then install on the **Plugins** tab |
| Desktop app, Code tab | Add the marketplace once with the terminal command, then click **+** next to the prompt box and select **Add plugins** (or **Plugins**). Not available in WSL sessions; in SSH sessions, hooks may not run |
| Claude Code on the web | Add the plugins on the [Customize screen](#install-in-claudeai-or-the-desktop-app), then start a new session. Plugins installed on your computer are not carried over |

### Share through a project in Claude Code

For a team that works in the same company repository. In that repository, run:

```bash
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git --scope project
claude plugin install rt-executive@claude-rental-team --scope project
claude plugin install rt-jurisdictions@claude-rental-team --scope project
```

Add the other departments the same way. This writes `.claude/settings.json`; commit it:

```json
{
  "enabledPlugins": {
    "rt-executive@claude-rental-team": true,
    "rt-jurisdictions@claude-rental-team": true
  },
  "extraKnownMarketplaces": {
    "claude-rental-team": {
      "source": {
        "source": "git",
        "url": "https://github.com/diegomarcello/claude-rental-team.git"
      }
    }
  }
}
```

Each teammate then:

1. Opens the repository in Claude Code and accepts the trust dialog, which registers the marketplace.
2. Runs `claude plugin install <plugin>@claude-rental-team --scope project` for each plugin listed. The file alone does not install them.

Cloud sessions do not add a marketplace listed only in this file.

An organization owner can instead put the same two keys in **Organization settings**, **Claude Code**, **Managed settings**, so that Claude Code registers the marketplace and installs the plugins at each member's next session.

## First use

Optional, before the setup: in a Cowork session with your company folder, attach the [preparation file](docs/assets/preparacao-claude.txt) (Portuguese; Claude answers in your language) and ask Claude to follow it. It first asks you to set a spending limit, then checks the plugins and Python, runs one test calculation and, with your permission, protects the company data in `.gitignore`. It was not tested in Cowork.

Not sure where to start? Run `/rt-executive:rt-guide` at any time.

Open your company folder in Cowork (desktop app) or in Claude Code, then run:

```
/rt-executive:company-setup
```

It asks for, and records in `company-context.md`, one block at a time. Answering "later" is always allowed.

| Setup item | What it asks | Needs |
|---|---|---|
| `company-context` | Identification, markets, business lines, responsible people, fees and policies | `rt-executive` |
| `approval-limits` | Each row of the approval table. Values in a filled example are not rules until confirmed | `rt-executive` |
| `collections-ladder` | Days, actions, owners, approvers and guarantor deadlines | `rt-finance` for the collections work |
| `template:collection-notice`, `template:receivables-aging` | Your model, a draft for review, or later | `rt-finance` |
| `template:lease-summary`, `template:move-inspection-record`, `template:tenant-application` | The same | `rt-property-management` |
| `knowledge-base` | Company documents, such as legal practices, to index | `rt-knowledge` |
| `brand` | Brand profile, content rules and brand material | `rt-marketing` |
| `marketing-tools` | Which external tools to connect and what each may do | `rt-marketing` |
| `market-data` | Whether to collect auction and agency listings, and where to store them | `rt-property-management` |

Installing runs no step of its own. `rt-executive` shows a reminder at the start of the first session after installation, and later whenever setup items are pending, in Cowork and Claude Code. The leasing skills also ask for what they need when you use them, even without `rt-executive`.

## Knowledge base (optional)

The knowledge base, the marketing tools and the market data run programs and read keys from environment variables. Their steps were written for Claude Code and were not tested in the desktop app.

`rt-knowledge` indexes company documents in a vector database that you connect: ChromaDB (local folder or your server) or Pinecone. It also needs an embedding model: Ollama or the ChromaDB default (both local), or an OpenAI compatible service.

```
/rt-knowledge:knowledge-setup
/rt-knowledge:knowledge-ingest
```

The setup installs Python packages only after you agree, in `private/knowledge/venv`. See [the plugin notes](knowledge/README.md) for what was tested and the limits.

## Marketing (optional)

```
/rt-marketing:brand-setup
/rt-marketing:rt-content-review
/rt-marketing:tools-setup
```

Run the brand setup once, ask for content normally and review it regularly. Files are kept in `marketing-content/`. External tools start as read only; see [the plugin notes](marketing/README.md) for which of them can publish.

## Market data (optional)

With `rt-property-management`:

```
/rt-property-management:market-data-setup
/rt-property-management:rt-market-collect all
/rt-property-management:market-data-schedule
```

Data stays in `private/market-data/`, with an optional copy to MongoDB (`pip install pymongo`, address in `RT_MONGODB_URI`) or Supabase (key in `SUPABASE_SECRET_KEY`). A person reads each site's terms before it is collected. Scheduled runs must be local. See [the plugin notes](property-management/README.md) for safeguards and what was tested.

## Protect your data

In your company project, add to `.gitignore`:

```
/company-context.md
/private/
```

Decide whether `company-templates/` and `marketing-content/` go into git. Never commit `company-context.md` to a public repository. API keys are set as environment variables and never typed into the chat.

## Update

On the Customize screen, select **Check for updates** on the marketplace, or turn on **Sync automatically**. A plugin is updated when its version changes. Company files stay in your project.

In Claude Code:

```bash
claude plugin marketplace update claude-rental-team
claude plugin update rt-executive@claude-rental-team
```

Repeat the second command for each installed plugin, then restart the session. Automatic updates are off for this marketplace unless you turn them on in `/plugin`.

## Troubleshooting

| Problem | What to do |
|---|---|
| "`/plugin` isn't available in this session" (or "environment") | Do not type the command or ask Claude to install. Use [the Customize screen](#install-in-claudeai-or-the-desktop-app) |
| No **Plugins** page | Plugins need a paid plan |
| No **Add marketplace** option, or the repository is refused | In an organization, see [Team and Enterprise members](#team-and-enterprise-members) |
| Claude Code: "SSH authentication failed" or "Permission denied (publickey)" | Add the marketplace with the full address, `https://github.com/diegomarcello/claude-rental-team.git` |
| Claude Code: "Filename too long" when adding the marketplace (Windows) | Run `git config --global core.longpaths true` and add it again |
| Claude Code: "Plugin not found in marketplace" | Check `claude plugin marketplace list`. If `claude-rental-team` is missing, adding it failed; if present, update it |
| "`python3` is not recognized" (Windows) | Install Python 3.12 or newer and make sure the `python3` command works in a new terminal |
| "Python 3.12 or newer is required" | Check `python3 --version` and install a newer version. The system `python3` of macOS can be older. If `private/knowledge/venv` was created with the old version, delete it and run the knowledge setup again |
| "collecting needs Python" | The Python found ignores some robots.txt rules. Install 3.14.5 or newer, or 3.13.14 or a later 3.13 |
| No setup reminder | Check that `rt-executive` is installed and `python3` works, then start a new session |
| Certificate verification failed (macOS, Python from python.org) | Run `Install Certificates.command` in the Python folder under Applications, or set `SSL_CERT_FILE=/etc/ssl/cert.pem`. Never disable verification |
| PDF cannot be read | Install `pypdf`; scanned files need OCR first |
