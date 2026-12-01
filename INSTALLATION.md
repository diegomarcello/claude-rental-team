# Installation

A guide in Portuguese with the same steps is in [docs](docs/README.md).

| Item | Value |
|---|---|
| Repository (public) | https://github.com/diegomarcello/claude-rental-team |
| Marketplace name | `claude-rental-team` |
| Plugins | `rt-<department>`; install `rt-executive` and `rt-jurisdictions` first, because the others refer to them |

## Choose where you use Claude

The steps depend on the app. `/plugin` is a Claude Code command: if the answer is that `/plugin` isn't available in this session or environment, nothing was installed. Follow the row for your app instead. Asking Claude in the chat to install the repository does not install it either.

| Where | How to install | What to expect |
|---|---|---|
| [Claude Code in a terminal](#claude-code-in-a-terminal) | `/plugin` or `claude plugin` | All components |
| [VS Code extension](#vs-code-extension) | `/plugins` | Claude Code |
| [Desktop app, Code tab](#desktop-app-code-tab) | Terminal once, then the **+** menu | Local sessions; not WSL or cloud sessions |
| [Cowork](#cowork-and-claudeai-chat) | **Customize** screen | Paid plan; the scripts were not tested there |
| [claude.ai chat](#cowork-and-claudeai-chat) | **Customize** screen | Paid plan; skills and commands only, no agents or hooks |
| [Claude Code on the web](#claude-code-on-the-web) | claude.ai account | Plugins of the account, in new sessions |

Only adding the marketplace and installing with `claude plugin` in a terminal was tested with this repository (see [CONTENT-REVIEW.md](CONTENT-REVIEW.md)). The steps for the other apps follow Anthropic's documentation as read in December 2026; button names can change.

## Requirements

- Claude Code, signed in, or a paid Claude plan for Cowork and claude.ai.
- Git, for Claude Code to download the repository.
- `python3` 3.12 or newer, for the scripts; they refuse older versions. Collecting market listings needs 3.14.5 or newer, or 3.13.14 or a later 3.13.
- A project folder for your company, separate from this repository.

## Claude Code in a terminal

Start Claude Code in your company folder and add the marketplace:

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
```

Use the full address. The short form `diegomarcello/claude-rental-team` can make Claude Code download over SSH, which fails on a computer without a GitHub SSH key.

Install the two base plugins:

```
/plugin install rt-executive@claude-rental-team
/plugin install rt-jurisdictions@claude-rental-team
```

Then the ones you use:

```
/plugin install rt-acquisitions@claude-rental-team
/plugin install rt-appraisal@claude-rental-team
/plugin install rt-legal@claude-rental-team
/plugin install rt-renovation@claude-rental-team
/plugin install rt-marketing@claude-rental-team
/plugin install rt-pre-sales@claude-rental-team
/plugin install rt-sales@claude-rental-team
/plugin install rt-crm@claude-rental-team
/plugin install rt-property-management@claude-rental-team
/plugin install rt-post-sales@claude-rental-team
/plugin install rt-finance@claude-rental-team
/plugin install rt-procurement@claude-rental-team
/plugin install rt-human-resources@claude-rental-team
/plugin install rt-technology-data@claude-rental-team
/plugin install rt-knowledge@claude-rental-team
```

Newer versions open the plugin panel for each `/plugin install`, to review it and choose a scope. Restart the session if Claude Code asks.

The same steps also work in the system terminal, outside Claude Code:

```bash
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
claude plugin install rt-executive@claude-rental-team
claude plugin install rt-jurisdictions@claude-rental-team
claude plugin list
```

Plugins are installed for your user by default. Add `--scope project` to share one with everyone who uses the company repository.

Adding the address installs what has been pushed to GitHub. To use a local clone instead:

```
/plugin marketplace add /path/to/claude-rental-team
```

## VS Code extension

1. Type `/plugins` in the prompt box to open **Manage plugins**.
2. On the **Marketplaces** tab, enter `https://github.com/diegomarcello/claude-rental-team.git` and add it.
3. On the **Plugins** tab, search for `rt-executive`, click **Install** and choose the scope.
4. Repeat for `rt-jurisdictions` and the departments you use.

## Desktop app, Code tab

1. Add the marketplace once, in a system terminal (requires the `claude` command): `claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git`.
2. In a local session, click **+** next to the prompt box and select **Add plugins**. Depending on the version, it is **Plugins**, then **Browse plugins** or **Manage plugins**.
3. Select each plugin and choose the scope.

Plugins are not available in WSL sessions. In SSH sessions, hooks may not run.

## Cowork and claude.ai chat

1. Open **Customize** in the left sidebar, then **Plugins**.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `diegomarcello/claude-rental-team`.
4. Install `rt-executive`, `rt-jurisdictions` and the departments you use.

To update, use **Check for updates** on the marketplace, or turn on **Sync automatically**.

| Limit | Detail |
|---|---|
| Chat | Agents and hooks do not run, including the setup reminder |
| Company files | The setup, the content library and the market data are files in a project folder. Use Claude Code or Cowork with your company folder |
| Scripts | Not tested in Cowork or chat. Do not rely on a calculation that the script did not run |
| Organization distribution | Syncing a marketplace for a whole organization requires a private or internal repository, so it needs a private copy of this one |

## Claude Code on the web

`/plugin` does not install plugins in a cloud session. Add the marketplace and the plugins to your account at [claude.ai/customize/plugins](https://claude.ai/customize/plugins), then start a new session. Plugins installed on your computer are not carried over, and a marketplace listed only in the repository's `.claude/settings.json` is not added there.

## First use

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

Claude Code has no step that runs during installation. `rt-executive` shows a reminder at the start of the first session after installation, and later whenever setup items are pending. The leasing skills also ask for what they need when you use them, even without `rt-executive`.

## Knowledge base (optional)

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

In Claude Code:

```bash
claude plugin marketplace update claude-rental-team
claude plugin update rt-executive@claude-rental-team
```

Repeat the second command for each installed plugin, or use the `/plugin` menu, then restart the session. A plugin is updated when its version changes. Automatic updates are off for this marketplace unless you turn them on in `/plugin`. For Cowork and claude.ai, see [above](#cowork-and-claudeai-chat). Company files stay in your project.

## Troubleshooting

| Problem | What to do |
|---|---|
| "`/plugin` isn't available in this session" (or "environment") | The command does not run in that app. See [Choose where you use Claude](#choose-where-you-use-claude) |
| "SSH authentication failed" or "Permission denied (publickey)" | Add the marketplace with the full address, `https://github.com/diegomarcello/claude-rental-team.git` |
| "Filename too long" when adding the marketplace (Windows) | Run `git config --global core.longpaths true` and add it again |
| "Plugin not found in marketplace" | Check `claude plugin marketplace list`. If `claude-rental-team` is missing, adding it failed; if present, update it |
| "`python3` is not recognized" (Windows) | Install Python 3.12 or newer and make sure the `python3` command works in a new terminal |
| "Python 3.12 or newer is required" | Check `python3 --version` and install a newer version. The system `python3` of macOS can be older. If `private/knowledge/venv` was created with the old version, delete it and run the knowledge setup again |
| "collecting needs Python" | The Python found ignores some robots.txt rules. Install 3.14.5 or newer, or 3.13.14 or a later 3.13 |
| No setup reminder | Check that `rt-executive` is installed and `python3` works, then start a new session |
| Certificate verification failed (macOS, Python from python.org) | Run `Install Certificates.command` in the Python folder under Applications, or set `SSL_CERT_FILE=/etc/ssl/cert.pem`. Never disable verification |
| PDF cannot be read | Install `pypdf`; scanned files need OCR first |
