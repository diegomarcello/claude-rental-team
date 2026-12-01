# Knowledge

Company documents indexed in a vector database and searched by the other departments.

Plugin: `rt-knowledge` · Status: draft.

## Install

In claude.ai or the Claude desktop app (paid plan):

1. Open **Customize**, then **Plugins**.
2. Once per account: click **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-knowledge`. It works with `rt-executive` and `rt-jurisdictions`, so add them too.

Limits of each app, sharing with other people and Claude Code: [installation guide](https://github.com/diegomarcello/claude-rental-team/blob/main/INSTALLATION.md).

## Requirements

`python3` 3.12 or newer (also for `private/knowledge/venv`); `chromadb` 1.5.4 or later for Chroma; `pypdf` for PDF files; an embedding service. On macOS with Python from python.org, install its certificates before using external services.

## Skills

- `router-knowledge`
- `knowledge-setup`
- `knowledge-ingest`
- `knowledge-search`

## Document categories

`legal-practice`, `contract-template`, `company-policy`, `procedure`, `case-guidance`, `brand-guide`, `marketing-content`, `campaign`, `other`.

## External components

| Component | Supported | Tested |
|---|---|---|
| ChromaDB, local folder | yes | with `chromadb` 1.5.9 |
| ChromaDB, own server | yes | with a local server, without authentication |
| Pinecone, document index (API 2026-07) | yes | only against a simulation of the documented requests |
| Ollama embeddings | yes | with `all-minilm` |
| ChromaDB default embeddings | yes | locally |
| OpenAI compatible embeddings (OpenAI, Voyage AI) | yes | only against a simulation |

## Where data stays

`<project>/private/knowledge/` holds the configuration, the document list and the text chunks. The vector database receives vectors, ids, jurisdiction and category. Approval for external destinations is stored in `~/.claude-rental-team/knowledge-approvals.json`.

## Limits

- Vectors can allow partial reconstruction of the text: treat the vector database as holding sensitive data.
- `approve` and `--allow-personal-data` record what they are given; they cannot verify who decided. Review those commands before allowing them.
- Text is read from `.txt`, `.md`, `.docx` (body only: headers, footers and footnotes are ignored) and `.pdf`. No OCR.
- The personal data check is a pattern search and misses names and addresses.
- Users share the knowledge base by sharing the `private/knowledge/` folder.
- No per-user access control: whoever can open the project can search every document.
