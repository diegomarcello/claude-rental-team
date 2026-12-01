# Company documents

The company can upload its own legal practices, opinions, templates, policies and procedures. They are indexed in a vector database that the company connects itself, and the skills then consult them.

> **Optional, external component.** The vector database and the embedding model are chosen, installed and paid for by the company. Without them, the rest of the package works normally.

## How it works

1. **Reading.** The file is read on the computer and split into passages.
2. **Review.** A check looks for personal data before anything is sent.
3. **Embedding.** A model turns each passage into a numeric representation.
4. **Indexing.** The vector database stores that representation.
5. **Search.** In a request, Claude finds the nearby passages and cites the source.

## Supported components

| Vector database | Where the vectors live | What is needed |
|---|---|---|
| Local ChromaDB | In the project folder | The `chromadb` Python package |
| ChromaDB on a server | On the company's server | Address and, if any, a token |
| Pinecone | In the Pinecone cloud | Account, document index and key |

| Embedding | Where the text goes | Note |
|---|---|---|
| Ollama, `bge-m3` model | Stays on the computer | Multilingual, suited to Portuguese |
| ChromaDB default | Stays on the computer | A model aimed mainly at English |
| Service compatible with the OpenAI API | To the chosen provider | Includes OpenAI and Voyage AI; needs a key |

Local ChromaDB with Ollama sends no data off the computer once the programs and the model are installed.

## Install and connect

Add the `rt-knowledge` plugin on the [plugins screen](getting-started.md#1-install-in-claude-ai-or-the-app). The setup runs programs and reads keys from environment variables: it was written for Claude Code and has not been tested in the app.

```
/rt-knowledge:knowledge-setup
```

The same step is offered in the [company setup](getting-started.md). Claude asks which combination you want, guides the installation and tests the connection. Access keys are set as environment variables in the terminal. **Never type them in the conversation.**

## Upload documents

```
/rt-knowledge:knowledge-ingest
```

Accepted formats: `.txt`, `.md`, `.docx` and `.pdf` with selectable text, up to 20 MB. Scanned documents need text recognition first.

| Question | Options |
|---|---|
| Type | Legal practice, contract template, policy, procedure, case guidance, brand guide, marketing content, campaign or other |
| Country | Brazil, United States, Europe or all |
| Status | Draft or approved, with who approved |

Before upload, Claude shows a preview with the number of passages, possible personal data and external destinations. Uploading the same file again updates the content. You can also list, remove and reindex.

## Search

Just make the request normally, or ask directly:

| Request | Expected result |
|---|---|
| "What does our legal practice say about the security deposit?" | Passages cited with title, section and status |
| "Review this contract against our approved templates" | A review that shows where the text departs from the template |

## Which source prevails

1. The law and official rules named in the country reference.
2. The decisions confirmed in `company-context.md`.
3. Approved company documents.
4. Draft documents, as information only.

When a document conflicts with the law or a confirmed decision, Claude must show both and say who resolves it.

## Where the data lives

| Data | Location |
|---|---|
| Passage text, document list and configuration | `private/knowledge/` in the company project |
| Vectors, identifiers, country and type | The chosen vector database |
| Text and search questions, if the embedding service is external | The contracted provider |
| Record of the authorization to send outside | The user's home folder on the computer |

## Care and limits

- Upload anonymized copies. Cases with names and documents under confidentiality require a decision from whoever answers for data protection.
- The personal data check looks for patterns, such as a CPF and an email. It does not recognize names or addresses.
- Vectors may allow part of the text to be rebuilt. Treat the vector database as a place for sensitive data.
- The authorization to send outside and the release of personal data are recorded when Claude runs the command after your answer. The program does not confirm the identity of whoever authorized: check the commands before you allow them.
- There is no per-user access control: whoever opens the project searches all the documents.
- To share the knowledge base with the team, you must share the `private/knowledge/` folder through a channel the company controls.
- Headers, footers and footnotes of `.docx` files are not read.
- The connection to Pinecone and to external embedding services was tested only in simulation. Run a test with fictitious data before use.
