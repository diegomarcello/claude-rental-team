# How it works

Each department of the company is an independent plugin. The company installs only the departments it uses, and Claude then follows the processes described in them.

## The parts

| Part | What it is | Example |
|---|---|---|
| Plugin | The package of one department | `rt-finance` |
| Skill | The script for one task: inputs, process, rules, approval and test cases | `rt-finance:collections` |
| Router | The skill that chooses which other skill handles the request | `rt-finance:router-finance` |
| Agent | A specialized role that brings together one or more skills | `rt-lease-admin` |
| Command | A shortcut started only by a person | `/rt-finance:rt-owner-payout` |
| Reference | The skill's content for one country | `brazil.md` |
| Known issues | Corrections that take precedence over the reference | `known-issues.md` |
| Jurisdictions | Country rules shared by the departments | `rt-jurisdictions:jurisdiction-lookup` |
| Script | A calculation or record made by a program, not estimated | `accounts_receivable.py` |
| Company setup | The questions about the decisions the skills use | `/rt-executive:company-setup` |
| Session reminder | A reminder of pending setup when a session starts in Cowork or Claude Code | `rt-executive` |
| Knowledge base | Company documents in a vector database | `rt-knowledge` |
| Content library | Versions, approvals and publications of marketing | `rt-marketing:content-production` |
| External tool | A platform connected by the company, by key or MCP server | `rt-marketing:tools-setup` |
| Market collection | Auction and agency listings in a database | `rt-property-management:market-data-collect` |

## The path of a request

1. **Request.** The person describes the task in plain language or uses a command.
2. **Skill.** Claude loads the matching skill. If two fit, the router asks which one.
3. **Country.** The jurisdiction is identified. If it is not clear, Claude asks.
4. **Reference.** Claude reads only the reference for that country and the known issues.
5. **Company.** Claude consults the project's `company-context.md` and asks for what is missing.
6. **Documents.** If there is a knowledge base and the task depends on the company's practice, Claude searches for passages and cites the source.
7. **Delivery.** The result shows what was done, the calculations with their inputs and the pending items.
8. **Approval.** The delivery says who must approve. The decision always belongs to a person.

## Source of information

In each answer, the package tries to separate sources that have different weight, in this order:

| Type | Source | How to treat it |
|---|---|---|
| Legal rule | Country reference | Check the official source before deciding |
| Company decision | Confirmed `company-context.md` | Counts as an internal rule, within the law |
| Company document | Knowledge base | Approved ones guide; drafts only inform |
| Market practice | Country reference | Assess whether it holds in your market |

## Files in the company project

The package is installed through the [Claude plugins screen](getting-started.md#1-install-in-claude-ai-or-the-app) or Claude Code. The company's data stays in its own working folder, outside the plugins.

| File or folder | Content | Care |
|---|---|---|
| `company-context.md` | Profile, approval limits, rates, policies and confirmation table | Never publish |
| `company-templates/` | Company templates or drafts approved by the company | Use copies without personal data |
| `private/` | Documents that must not be versioned | Keep out of git |
| `private/knowledge/` | Configuration and text of the [indexed documents](company-documents.md) | Holds the full text of the documents |
| `private/market-data/` | Sources, local database and pending pages of the [market collection](market-collection.md) | Third-party data, not verified |
| `marketing-content/` | Brand profile, rules, [content pieces](content-and-marketing.md) and [tools](marketing-tools.md) | May hold addresses and unpublished campaigns |

Authorizations to collect from websites, send data to external services and publish are kept in each user's home folder, in `.claude-rental-team`. So they must be given on each computer.

## Confirming company decisions

`company-context.md` has a table called `Setup status`. An item counts as a company rule only when it is `confirmed` and records who confirmed it.

| Status | Meaning |
|---|---|
| `pending` | Not answered yet. Claude asks or marks the gap. |
| `confirmed` | An identified person stated that this is the real rule. |
| `not-applicable` | Does not apply to the company, with the reason recorded. |

Values filled in as examples do not become rules just by being in the file. This is especially true for the approval matrix and the collections ladder.

## Countries

| Region | Reference language | Note |
|---|---|---|
| Brazil | Portuguese | Includes the leasing pilot, with draft templates and calculations |
| United States | English | State rules only where the file cites them |
| Europe | English | Focus on Portugal, Spain, Germany and France |

Claude answers in the language of the person asking.
