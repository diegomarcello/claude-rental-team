# Getting started

You install on the Claude plugins screen. Then the company records its own decisions before the first real use.

## Requirements

- A paid Claude plan, in claude.ai or the desktop app. [Claude Code](#alternative-claude-code) is the alternative.
- For the company's files and programs: a working folder, separate from this repository, opened in Cowork or Claude Code.
- `python3` 3.12 or newer on the computer, for the setup reminder, the calculations, the documents, marketing and market collection. The programs refuse older versions. [Market collection](market-collection.md#how-the-site-is-accessed) needs 3.14.5 or newer, or 3.13.14 or a later 3.13.

| Optional | When it is needed |
|---|---|
| ChromaDB or a Pinecone account | To index [company documents](company-documents.md) |
| Ollama or an embedding service | To turn the documents into vectors |
| `pypdf` package | To read PDF files |
| Accounts and keys of the platforms | For the [external tools](marketing-tools.md) |
| MongoDB or Supabase | To copy the [market collection](market-collection.md) to your own database |

## Costs and spending limit

> **Notice.** Using Claude and the plugins consumes your plan usage and can create charges. claude-rental-team does not control or track spending, and instructions given to Claude do not work as a limit. Whoever uses it is responsible for the charges. Set the limit before the first use.

| Choice | How to set it up on Pro or Max | What happens |
|---|---|---|
| Plan only (recommended) | In [Settings, Usage](https://claude.ai/settings/usage), keep **Usage credits** off | No charge beyond the subscription; at the plan limit, you wait for the renewal |
| Monthly cap, such as US$ 20 | On the same screen, turn **Usage credits** on, use **Adjust limit** to set the monthly limit and keep auto-reload off | Use above the plan is deducted from purchased credits, up to the limit or the balance |

| Situation | What to do |
|---|---|
| Team or Enterprise | The organization owner sets it in [Organization settings, Usage](https://claude.ai/admin-settings/usage). The limit can be exceeded by a small amount. On usage-billed Enterprise, credits do not apply |
| Claude Code with `ANTHROPIC_API_KEY` | Use may be billed through the API instead of the plan. Check with `/status`; to use the plan, remove the variable. The API limit is set in [Spend limits](https://platform.claude.com/settings/spend-limits) |
| External services | Document embedding, Pinecone, Supabase, MongoDB and paid ads are billed by the providers. Set the limit with each one |

Long tasks, agents, sending many documents and scheduled collections consume more. The screen names follow the Anthropic documentation as consulted in December 2026.

## 1. Install in claude.ai or the app

1. Open **Customize** in the sidebar and then **Plugins** (or go to [claude.ai/customize/plugins](https://claude.ai/customize/plugins)).
2. Click **Add**, **Add marketplace** and **Add from a repository**.
3. Enter `diegomarcello/claude-rental-team`.
4. Add `rt-executive` (management) and `rt-jurisdictions` (jurisdictions) first, because the others rely on them.
5. Add the departments for your type of operation.
6. Open a new conversation and type `/` to see the installed skills.

> **Do not type `/plugin` or ask Claude to install the repository.** Neither one installs.

| Operation | Additional plugins |
|---|---|
| Rental management | `rt-property-management`, `rt-finance`, `rt-legal`, `rt-marketing`, `rt-pre-sales` |
| Sales and brokerage | `rt-marketing`, `rt-pre-sales`, `rt-sales`, `rt-appraisal`, `rt-legal`, `rt-finance`, `rt-post-sales` |
| Buy, renovate and resell | `rt-acquisitions`, `rt-appraisal`, `rt-legal`, `rt-renovation`, `rt-procurement`, `rt-marketing`, `rt-finance` |

To index your own documents, add `rt-knowledge`. For [market collection](market-collection.md), add `rt-property-management`. The full list is in [Departments](departments.md).

### What works where

| Part | Chat | Cowork |
|---|---|---|
| Skills and commands | Yes | Yes |
| Agents and the setup reminder | No | Yes, according to Anthropic |
| Company files: setup, content library and market data | No working folder | In the company folder |
| Programs, such as the calculations | Not tested | Not tested |

Do not trust a calculation that the program did not run.

With this repository, adding the catalog on that screen was tested. Except for what the [content review](https://github.com/diegomarcello/claude-rental-team/blob/main/CONTENT-REVIEW.md) records as tested, the other steps on this page follow the Anthropic documentation as consulted in December 2026; button names may change.

## 2. Set up the company

Before that, if you want, let Claude check the environment and prepare the folder with the [preparation file](prepare-with-claude.md).

Open the company folder in Cowork (desktop app) or Claude Code and run:

```
/rt-executive:company-setup
```

At any point, `/rt-executive:rt-guide` explains the plugins, recommends a skill or command for a task and shows which setup items are pending. It changes nothing.

The setup asks one block at a time. The last four items are optional and depend on the matching plugins.

| Item | What to provide |
|---|---|
| Company context | Identification, markets, business lines, owners, rates, guarantees, deadlines and systems |
| Approval limits | Each line of the matrix: operation, limit, who requests, who approves and evidence |
| Collections ladder | Days, action, channel, owner, approver and notice period to the guarantor |
| Leasing templates | Collection notice, receivables aging, lease summary, move inspection record and tenant application form |
| Company documents | Legal practices, opinions, templates, policies and procedures for the [knowledge base](company-documents.md) |
| Brand and content | Brand profile, mandatory texts, banned terms, review periods and [marketing](content-and-marketing.md) materials |
| External tools | Which [marketing tools](marketing-tools.md) to connect and what each may do |
| Market collection | Whether there will be [collection from auction and agency sites](market-collection.md), and where to store it |

For each leasing template, you can point to your own document without personal data, ask for a draft to review, leave it for later or mark it as not applicable. Answering "later" is always allowed: the item stays pending.

> **When the reminder appears.** Installing does not run any step. `rt-executive` shows a reminder in the first session after installation and shows it again while the project's `company-context.md` has pending items, in Cowork and Claude Code. The leasing skills also ask for what they need at the moment of use.

## 3. Protect the data

If the company folder is a git repository, add to the `.gitignore` file:

```
/company-context.md
/private/
```

Also consider whether `company-templates/` and `marketing-content/` should stay out of the repository. Access keys are set as environment variables and never typed in the conversation.

## 4. Check

- Confirm that the departments show as installed on the **Customize**, **Plugins** screen. In Claude Code, use `claude plugin list`.
- Open `company-context.md` and review the `Setup status` table.
- Make a test request with fictitious data, like those in [Daily use](daily-use.md).

## Share with other people

The repository is public. Another person needs no invitation, no GitHub account and no access to your Claude account: send them the address of this page or of the [repository](https://github.com/diegomarcello/claude-rental-team).

| Situation | What to do |
|---|---|
| One person, on their own account | The [installation steps](#1-install-in-claude-ai-or-the-app) |
| Member of a Team or Enterprise organization | The same steps, [if the organization allows it](#team-and-enterprise-members) |
| Owner who will release it to the organization | [Distribute to the organization](#distribute-to-the-organization) |
| Team that uses the company's same repository in Claude Code | [Share through the project](#share-through-the-project-in-claude-code) |

- Each person installs on their own account. Your installation does not reach anyone else.
- Installing does not share company data. `company-context.md`, the `private/` folder, the templates and the content stay in your working folder. Share them only through a private channel chosen by the company.
- Access keys and permissions that send data outside are set on each computer.

### Team and Enterprise members

Add the catalog yourself, as in the [installation](#1-install-in-claude-ai-or-the-app). If the options do not appear or the repository is refused, ask an organization owner to check:

| Setting | Effect |
|---|---|
| Skills | Must be on to use plugins |
| **User-created skills**, on the **Policy** tab | When off, members cannot add catalogs or upload plugins |
| Catalog lists in the managed settings of Claude Code (`strictKnownMarketplaces`, `blockedMarketplaces`) | Refuse repositories that are not allowed |

### Distribute to the organization

For Team and Enterprise plans. It requires the Owner or Primary Owner role (on Enterprise, also a custom role that manages the organization's libraries), with Cowork and Skills on.

An organization catalog cannot be synced from a public repository. Make a private copy: create an empty private repository in the organization's GitHub (a fork of a public repository stays public) and run:

```
git clone -c core.longpaths=true https://github.com/diegomarcello/claude-rental-team.git
cd claude-rental-team
git remote rename origin upstream
git remote add origin https://github.com/YOUR-ORG/claude-rental-team.git
git push -u origin main
```

1. Open **Organization settings**, **Plugins & skills** and the **Marketplaces** tab.
2. Select **Add** (**Add plugins** in some versions) and then **Sync from GitHub**.
3. Connect GitHub and, if asked, install the Claude GitHub App on the private repository.
4. Enter `YOUR-ORG/claude-rental-team`, choose the **Default access** and click **Create**.
5. To change a plugin, use the **Inventory** tab, the row menu and **Default access**.

| Default access | Members |
|---|---|
| **Required** | Have the plugin and cannot turn it off |
| **Installed by default** | Have the plugin and can turn it off |
| **Available to install** | Find it in **Customize**, **Plugins** and add it |
| **Not available** | Do not see the plugin |

Release `rt-executive` and `rt-jurisdictions` to everyone who receives another department.

To deliver a new version, update the private copy and check that the catalog synced; if not, use **Re-sync** on the **Marketplaces** tab:

```
git pull upstream main
git push origin main
```

Without a private repository, the owner can upload a `.zip` of each plugin folder (**Add** and then **Upload a plugin**) and repeat the upload with each new version.

## Alternative: Claude Code

Use it in place of the Customize screen if you work in Claude Code.

### Terminal

```
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
claude plugin install rt-executive@claude-rental-team
claude plugin install rt-jurisdictions@claude-rental-team
claude plugin list
```

Install each department with the same command and the plugin name. Inside a Claude Code session in the terminal, the equivalents are `/plugin marketplace add` and `/plugin install`.

Use the full address. The short form `diegomarcello/claude-rental-team` can make Claude Code download over SSH, which fails on a computer without a GitHub SSH key. You need Git. To use a local copy, give the folder path in place of the address.

### Other Claude Code apps

| App | How to install |
|---|---|
| VS Code extension | Type `/plugins`, add `https://github.com/diegomarcello/claude-rental-team.git` on the **Marketplaces** tab and install on the **Plugins** tab |
| Desktop app, Code tab | Add the catalog once with the terminal command, click **+** next to the message box and select **Add plugins** (or **Plugins**). Not available in WSL sessions; in SSH sessions, the automatic reminders may not run |
| Claude Code on the web | Add the plugins on the [Customize screen](#1-install-in-claude-ai-or-the-app) and open a new session. Plugins installed on the computer are not carried over |

### Share through the project in Claude Code

For a team that works in the same company repository. In that repository, run:

```
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git --scope project
claude plugin install rt-executive@claude-rental-team --scope project
claude plugin install rt-jurisdictions@claude-rental-team --scope project
```

Add the other departments the same way. The commands write the `.claude/settings.json` file; include it in git:

```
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

Then each colleague:

1. Opens the repository in Claude Code and accepts the folder trust prompt, which registers the catalog.
2. Runs `claude plugin install <plugin>@claude-rental-team --scope project` for each plugin listed. The file alone does not install.

Cloud sessions do not add a catalog that is listed only in this file.

Alternatively, the organization owner puts the same two keys in **Organization settings**, **Claude Code**, **Managed settings**, and Claude Code registers the catalog and installs the plugins in each member's next session.

## Common problems

| Symptom | What to do |
|---|---|
| Message that `/plugin` is not available | Do not type the command or ask Claude to install. Use the [Customize screen](#1-install-in-claude-ai-or-the-app) |
| The **Plugins** page does not appear | Plugins require a paid plan |
| The **Add marketplace** option does not appear, or the repository is refused | In an organization, see [Team and Enterprise members](#team-and-enterprise-members) |
| Claude Code: "SSH authentication failed" or "Permission denied (publickey)" | Add the catalog with the full address, `https://github.com/diegomarcello/claude-rental-team.git` |
| Claude Code: "Filename too long" when adding the catalog (Windows) | Run `git config --global core.longpaths true` and add it again |
| Claude Code: "Plugin not found in marketplace" | Check with `claude plugin marketplace list`. If `claude-rental-team` does not appear, adding failed; if it appears, update the catalog |
| "`python3` is not recognized" (Windows) | Install Python 3.12 or newer and make sure the `python3` command works in a new terminal |
| Message "Python 3.12 or newer is required" | Check with `python3 --version` and install a newer version. The `python3` that ships with macOS may be old. If the knowledge base was set up with the old version, delete `private/knowledge/venv` and redo the setup |
| Message "collecting needs Python" | The Python found ignores some `robots.txt` rules. Install 3.14.5 or newer, or 3.13.14 or later in the 3.13 series |
| The setup reminder does not appear | Check that `rt-executive` is installed and `python3` works, and open a new session |
| Certificate failure on macOS, with Python from python.org | Run **Install Certificates.command** in the Python folder under Applications. Never turn verification off |
| A PDF is not read | Install `pypdf`; scanned documents need text recognition |

## Updates

On the **Customize** screen, use **Check for updates** on the catalog or turn on **Sync automatically**. A plugin is updated when its version changes. The company's files stay in the working folder and are not replaced.

In Claude Code:

```
claude plugin marketplace update claude-rental-team
claude plugin update rt-executive@claude-rental-team
```

Repeat the second command for each installed plugin and restart the session. Automatic update is off for this catalog unless you turn it on in `/plugin`.
