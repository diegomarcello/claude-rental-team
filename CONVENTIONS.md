# Conventions

## Names

- Folders and files: lowercase `kebab-case`, in English.
- `SKILL.md`, agents, commands and repository documents are in English. Brazil references and the site under `docs/content/` are in Portuguese.
- Plugins: `rt-<folder>`. Agents: `rt-<role>`. Commands: `rt-<action>`.
- Skill names are unique across the repository and never equal a Claude Code built-in command (`review`, `status`, `help`, ...).
- Each department has one `router-<department>` skill (`jurisdictions` has none).

## Frontmatter

| File | Fields |
|---|---|
| `SKILL.md` | `name`, `description`, `license`, `metadata` |
| Agent | `name`, `description`, `model` |
| Command | `description`, `argument-hint`, `disable-model-invocation` |

Every skill and agent `description` starts with "Use when". A skill description ends with `PT: <title>`, used by the site; routers and `jurisdiction-lookup` are the exception.

## plugin.json

Only `name`, `description`, `version`, `author`, `homepage`, `repository`, `license`, `skills`. Claude Code rejects unknown keys.

## Versions

All plugins, skills and the marketplace share one version. Record each version in `CHANGELOG.md`.

## Skill content

Skills about country rules use this layout. Operational skills (setup, knowledge, content, tools and market data) have no country references.

```
<skill>/
├── SKILL.md                      how to use, handoffs, guardrails
├── references/brazil.md          Portuguese
├── references/united-states.md
├── references/europe.md
├── references/known-issues.md    optional; overrides the references
├── assets/                       business templates
└── scripts/                      deterministic calculations
```

Skills are `status: draft` until a qualified professional signs off.

## Company setup

A skill that depends on a company decision asks for it when used and records nothing without the user's confirmation. Item names in the `Setup status` table are defined in `executive/skills/company-setup/assets/setup-status.md` and `executive/hooks/setup_check.py`; change both together.

## Company documents

Every skill carries the guardrail that sends it to `rt-knowledge:knowledge-search`, except `company-setup` and the `knowledge` skills. Plugins never read each other's files, so refer to the skill by name.

## Plugin tools

A tool shared by several skills goes in `<plugin>/scripts/` and is called with `${CLAUDE_PLUGIN_ROOT}`. It runs on Python 3.12 or newer, uses the Python standard library unless an optional component requires more, prints JSON, exits with code 2 on a problem the user can fix, and has tests in `tests/`. Every script that can be run starts with the Python version check, copied from another script because plugins cannot share files; `tests/test_python_version.py` verifies it.

## External services

- Keys come only from environment variables and are never written, printed or requested in the chat.
- A project file cannot choose where a key goes, or the destination needs approval stored outside the project.
- Permissions that send data out or write to a service are approved on each computer.
- Do not follow redirects or disable certificate verification.
- State in the plugin README what was tested with the real service.

## Project folders

| Path in the company project | Used by |
|---|---|
| `company-context.md` | all plugins |
| `company-templates/` | setup questions |
| `private/knowledge/` | `rt-knowledge` |
| `private/market-data/` | `rt-property-management` |
| `marketing-content/` | `rt-marketing` |
