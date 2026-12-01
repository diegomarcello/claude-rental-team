# Installation

A guide in Portuguese with the same steps is in [docs](docs/README.md).

## Requirements

- Claude Code, signed in.
- `python3` 3.12 or newer; the scripts refuse older versions. Collecting market listings needs 3.14.5 or newer, or 3.13.14 or a later 3.13.
- A project folder for your company, separate from this repository.

## Add the marketplace

Run inside Claude Code, from your company folder.

```
/plugin marketplace add diegomarcello/claude-rental-team
```

This installs what has been pushed to GitHub. To use a local clone instead:

```
/plugin marketplace add /path/to/claude-rental-team
```

## Install plugins

Install `rt-executive` and `rt-jurisdictions` first; the other departments refer to them.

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

```
/plugin marketplace update claude-rental-team
```

Then update the installed plugins in the `/plugin` menu. Company files stay in your project.

## Troubleshooting

| Problem | What to do |
|---|---|
| "Python 3.12 or newer is required" | Check `python3 --version` and install a newer version. The system `python3` of macOS can be older. If `private/knowledge/venv` was created with the old version, delete it and run the knowledge setup again |
| "collecting needs Python" | The Python found ignores some robots.txt rules. Install 3.14.5 or newer, or 3.13.14 or a later 3.13 |
| No setup reminder | Check that `rt-executive` is installed and `python3` works, then start a new session |
| Certificate verification failed (macOS, Python from python.org) | Run `Install Certificates.command` in the Python folder under Applications, or set `SSL_CERT_FILE=/etc/ssl/cert.pem`. Never disable verification |
| PDF cannot be read | Install `pypdf`; scanned files need OCR first |
