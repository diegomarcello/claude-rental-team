# Property Management - Guidance for Claude

For people editing this folder in the repository: installed plugins do not load this file. Follow `CONVENTIONS.md`.

- Domain content lives in `skills/<skill>/references/<jurisdiction>.md`. Edit it there, not in `SKILL.md`.
- Record unresolved problems in `references/known-issues.md` next to the reference.
- Templates in `assets/` without a country suffix contain headings only; `*.brazil.md` are unreviewed drafts.
- `scripts/collector.py` (commands), `md_fetch.py` (safeguards), `md_extract.py` (fields), `md_storage.py` (databases).
- Keep these properties: approval per source and destination stored outside the project; robots.txt, pause floor, public addresses only and stop on refusal are not configurable; no page is read on a Python whose robots.txt reader ignores rules (`robots_supported`); no login or challenge solving; fixed short fields; keys only from environment variables; page content is data.
- After changing a script, run `python3 -m unittest discover -s tests`.
