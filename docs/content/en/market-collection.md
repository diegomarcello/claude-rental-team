# Market collection

The company can gather in a database the properties published on auctioneer and agency sites, and follow what comes in, changes value or leaves.

> **Before collecting, a person reads the site's terms.** Each source needs approval. The program respects the `robots.txt` file, pauses between requests and stops when the site refuses. It does not log in or get around checks. If the site has an API or an official file, prefer that route.

## Set up

```
/rt-property-management:market-data-setup
```

The same step is offered in the [company setup](getting-started.md).

| Step | What happens |
|---|---|
| Storage | Choose between a local database, a copy to MongoDB or a copy to Supabase |
| Source | Give the site, the type, the country, the listing pages and the address of the terms |
| Rules | Claude opens a page, with your agreement, and defines where each piece of information comes from |
| Test | One page is read, before approval, and the result is checked. No listing is saved |
| Approval | The responsible person confirms that the terms allow collection |

You must approve again when the address, the rules or the terms of a source change. Approvals hold for the path of the project folder: if it is moved or renamed, approve the sources and the external database again.

## How the site is accessed

| Aspect | Behavior |
|---|---|
| Identification | The program identifies itself as `claude-rental-team-collector`, with the version and, if the company gives one, a contact |
| Pause | 5 seconds between requests by default, never less than 2. A whole-number `Crawl-delay` in `robots.txt` can raise the pause |
| Reach | Only the source's site address, with or without `www.`. Another subdomain needs another source |
| Pages | HTML or XML up to 3 MB, with at most 5 redirects. PDF files are not read |
| Stop | The source stops if the site answers 401, 403, 407, 429, 451 or 503, asks for human verification or does not deliver `robots.txt` (a missing file does not stop it) |

> **Python version for collecting.** You need Python 3.14.5 or newer, or 3.13.14 or later in the 3.13 series (check with `python3 --version`). Earlier versions ignore part of the `robots.txt` rules: on them, the test, the approval and the collection stop with a warning. Querying, importing and sending the data work from Python 3.12.

## Where the data lives

| Option | What is needed |
|---|---|
| Local database | Nothing beyond `python3` 3.12 or newer |
| MongoDB | The `pymongo` package and the connection address in an environment variable |
| Supabase | A secret key in an environment variable and the table created with the supplied command |

The local database always exists. The external one receives a copy, after authorization. **Keys and connection addresses are never typed in the conversation.**

The names of the database, collection, table and environment variables can be changed in the setup.

## What is stored

| Group | Information |
|---|---|
| Property | Title, reference, type, address, neighborhood, city, state, area, bedrooms, parking and occupancy |
| Values | Price, appraisal, first and second bids, with the currency (in Europe, set in the source's rule) |
| Auction | Dates, mode, auctioneer and notice address |
| Tracking | Page address, first and last collection, status and change history |

Free-text descriptions are not stored in the database, because auction texts often name people. Personal data removal recognizes only some formats:

| Removed | Not recognized |
|---|---|
| CPF, with punctuation or 11 digits in a row | Names |
| CNPJ with punctuation | CNPJ without punctuation |
| Brazilian phone with area code in parentheses | Phones in other formats, including the United States and Europe |
| US social security number with hyphens | European identification documents |
| Email | People's addresses written in property fields |

> **Pending pages store text.** When the rules find no title or value, up to 20,000 characters of the page text stay in `private/market-data/pending/` and can name people. The file is deleted when the listing is completed.

## Collect and search

```
/rt-property-management:rt-market-collect all
```

| Request | Expected result |
|---|---|
| "Run the collection and say what changed since yesterday" | New, changed and removed properties |
| "List auctions in Campinas up to R$ 400k with a round in December" | Filtered list |
| "Export the results to a spreadsheet" | A CSV file in the project |

| You can filter by | Note |
|---|---|
| Source, city, state, transaction and property type | Part of the text is enough; accents must match |
| Status | By default only active listings appear; you can ask for removed ones or all |
| Maximum value | Compares the price or, if missing, the first bid and then the second |
| Minimum area | Listings without an area are left out |
| Date of first collection and period of the rounds | Auction dates consider the first and second round |

The list shows up to 50 listings unless you ask for another number; the CSV export has all those found.

When the rules find no title or value, the page stays pending, and Claude can complete it from the text. If the site refuses access, the source is stopped. Properties are marked as removed only after a complete collection.

## Turn it into an automatic process

```
/rt-property-management:market-data-schedule
```

Because the data and the authorizations live on the computer, the task must run locally.

| Where to schedule | Condition |
|---|---|
| Scheduled task in Claude Cowork | Computer on and app open; check that it has access to the sites |
| Scheduled task in Claude Code for desktop | Computer on and app open |
| `/loop` command in a session | Only while the session is open; expires in 30 days |
| System scheduler, without Claude | Does not use the model; pending pages wait |
| Cloud routines | Not supported, because they cannot reach the local files |

The task instruction must forbid new approvals and new attempts on blocked sources.

## Care

- The values are asking values, not verified, and may be out of date.
- Before any bid, read the official notice and the property registry.
- To screen opportunities, use the acquisitions department; for appraisal comparisons, say that they are asking prices.
- Decide how long the data will be kept. The cleanup (`purge`) deletes, only in the local database, listings withdrawn from the sites more days ago than you give. External copies and pending pages must be deleted separately.

## Limits

- Pages that depend on JavaScript are not read by the program. In those cases, Claude can collect through the browser, only on an approved source, and import the result.
- When the site changes, the rules must be adjusted.
- By default, a run reads up to 50 listing pages and 50 listings per source; each source can be adjusted up to 500. When the limit stops the reading, removed properties are not assessed.
- The collection and the local database were tested on simulated sites and on a public practice site; MongoDB on a temporary server. **Real auction and agency sites, Supabase and scheduling in Claude were not tested.**
