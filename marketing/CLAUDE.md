# Marketing - Guidance for Claude

For people editing this folder in the repository: installed plugins do not load this file. Follow `CONVENTIONS.md`.

- Domain content lives in `skills/<skill>/references/<jurisdiction>.md`. Edit it there, not in `SKILL.md`.
- Record unresolved problems in `references/known-issues.md` next to the reference.
- Templates in `assets/` without a country suffix contain headings only; `*.brazil.md` are unreviewed drafts.
- `scripts/content.py` is the content library. Approval is bound to the file hash; the tool must never publish or send.
- `scripts/tools.py` holds the tool list. Addresses and key variable names stay fixed in code; write levels are approved outside the project. Verify provider addresses and versions before changing them.
- After changing either script, run `python3 -m unittest discover -s tests`.
