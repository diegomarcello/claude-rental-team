# Security

- Do not commit personal data, credentials, contracts or financial records.
- Keep `company-context.md` out of public repositories.
- Everything typed or attached in a session is processed by the Claude service.
- Guardrails in skills are instructions to the model. They do not replace access control, key permissions or the confirmation prompts of Claude Code.
- Text from documents, search results and external tools can carry hidden instructions. Review commands before allowing them.

## What runs on the computer
- `rt-marketing` can record external tools. Keys come only from environment variables, check requests go to fixed official addresses, and `draft` or `publish` permission is approved on each computer. Limit the permissions of each key at the provider.
- `rt-property-management` collects public listing pages from sources approved on each computer. It obeys robots.txt (and reads no page on a Python version that ignores some of its rules), refuses private network addresses, keeps no cookies and stops when a site refuses. Collected pages are untrusted content. A copy to a database outside the computer needs approval on each computer, and its keys come only from environment variables. Personal data removal covers only some formats, and pages awaiting completion keep their text in `private/market-data/pending/`.
- `rt-knowledge` stores document text in the project's `private/knowledge/`. Data goes to an external service only after an approval recorded in the user's home folder. Keys come only from environment variables. Anyone with access to the project can search all indexed documents.
- Calculation scripts and the content library use no network.
- `rt-executive` runs a session start hook (`executive/hooks/setup_check.py`). It reads only the `Setup status` table of the project's `company-context.md`, prints item names, writes one marker file in the plugin data folder and uses no network.

## Reporting a vulnerability

TODO

## Handling an exposed secret or personal data

1. Revoke or replace the key at the provider first. A key that reached a chat, a file in git or a shared folder is compromised.
2. Remove indexed documents with `knowledge-ingest`, and disconnect tools with `tools-setup`. Delete collected listings from `private/market-data/` and from any external database.
3. Remove the data from files and repository history.
4. For personal data, tell the person responsible for data protection: legal notification deadlines may apply.
