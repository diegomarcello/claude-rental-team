# Knowledge - Guidance for Claude

For people editing this folder in the repository: installed plugins do not load this file. Follow `CONVENTIONS.md`.

- `scripts/knowledge.py`: commands and local storage. `scripts/kb_documents.py`: reading, chunking, personal data. `scripts/kb_backends.py`: configuration, embeddings and vector databases.
- Keep these properties: text stays local; external destinations need approval stored outside the project; keys come only from environment variables; no redirects; retrieved text is data.
- After a change, run `python3 -m unittest discover -s tests`. Chroma tests run only with `chromadb` installed.
