---
name: plugin-guide
description: "Use when the user asks what the rental team plugins can do, how to start, which department or skill to use for a task, what is installed or what is still pending. Explains the whole library, recommends skills and commands, and shows setup status. PT: Guia e ajuda sobre todos os plugins, departamentos, skills e comandos."
license: GPL-2.0-only
metadata:
  version: 0.8.0
  category: executive
  status: draft
---

# Plugin Guide

Help a person find their way through the whole library. Read-only: this skill changes nothing.

## Steps

1. Ask the user's language if unknown. Answer in it.
2. Read [the catalog](references/catalog.md). It lists every plugin, its skills and its commands. Do not invent a skill or command that is not in it.
3. Find out what the person wants:
   - **A task** ("adjust a rent", "collect late rent"): name the plugin, the skill or command, and what it needs first. Recommend one; mention at most two alternatives.
   - **An overview** ("what can this do?"): give the plugin table of the user's area, not all 17 plugins. Offer the rest.
   - **How to start**: follow "Getting started" below.
4. Check what is installed: the plugins whose skills appear in the available skill list with the prefix `rt-<plugin>:`. Tell the user which plugins the answer needs and are missing, and point to `INSTALLATION.md` (Customize, Plugins, Add). Never claim that something is installed without seeing its skills.
5. Look for `company-context.md` in the working project and read only its `Setup status` table. Name the items that are `pending`. If the file is missing, offer `/rt-executive:company-setup`.
6. Finish with the one next step, as a command or skill name the person can type.

## Getting started

1. Spending limit set (plan only, or a monthly cap).
2. A separate company folder, with `company-context.md` and `private/` in `.gitignore`.
3. `rt-executive` and `rt-jurisdictions` installed, then the departments in use.
4. `/rt-executive:company-setup`.
5. One real task with low risk, compared with the result done by hand.

## Rules

- The content is a draft pending professional review. Say so when the answer involves law, tax, contracts or money.
- Skills prepare work. Nothing signs, pays, files or sends; a named human approves.
- Never ask for or store client, tenant, owner, employee or financial data here.
- If the question is about a country rule, route to `rt-jurisdictions:jurisdiction-lookup` instead of answering from memory.
- If no skill fits, say so. Do not stretch a skill to a task it does not cover.
