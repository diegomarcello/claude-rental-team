# TODO

This file is the source for new GitHub issues. Each item becomes one issue.

The text obeys the rules of ASD-STE100 Simplified Technical English.

> **WARNING:** Do not put personal data, client data or keys in an issue. The repository is public.

## How to create an issue

1. Select one item from the [list of items](#list-of-items). Start with priority P1.
2. Search for an open issue about the same subject: `gh issue list --search "<words>"`.
3. If an issue exists, do not create a new one.
4. Use the item title as the issue title.
5. Copy the sections **Problem**, **Tasks** and **Done criteria** into the issue.
6. Add the labels of the item.
7. Write the priority in the first line of the issue.
8. Create the issue.
9. Write the issue number in the column **Issue** of the list.
10. When you close the issue, remove the item from this file.

## Issue template

```markdown
Priority: P1, P2 or P3

## Problem
What is incorrect or not available. Give the file.

## Tasks
1. One instruction for each step.

## Done criteria
- A result that a person can examine.
```

Command:

```bash
gh issue create --title "<title>" --label "<label>" --body-file <file>
```

## Priority

| Priority | Meaning |
|---|---|
| P1 | A risk of damage: incorrect legal data, exposed data or a build that fails. Do it first. |
| P2 | A limit for real use: no review, no test or an incorrect value. |
| P3 | An improvement. The package operates without it. |

## Rules for the text

1. Write the issue in English.
2. Start each title with a verb.
3. Write instructions in the imperative form.
4. Write one instruction in each sentence.
5. Use a maximum of 20 words in an instruction.
6. Use a maximum of 25 words in a description.
7. Use the active voice.
8. Use one word for one idea.
9. Use a maximum of three nouns together.
10. Use a vertical list for three or more related items.

### Technical names and technical verbs

| Type | Words |
|---|---|
| Names | branch, check, CI, collector, issue, job, jurisdiction, label, marketplace, plugin, reference, repository, review, script, skill, template, workflow |
| Verbs | approve, collect, commit, install, merge, publish, push, release, validate |

## List of items

| Item | Priority | Title | Labels | Issue |
|---|---|---|---|---|
| [TD-01](#td-01) | P1 | Repair the Python 3.9 job in the CI | `bug` | |
| [TD-02](#td-02) | P1 | Examine the content package in the repository | `question` | |
| [TD-03](#td-03) | P1 | Correct the United States money laundering rule | `bug`, `help wanted` | |
| [TD-04](#td-04) | P1 | Correct the United States telephone consent rule | `bug`, `help wanted` | |
| [TD-05](#td-05) | P1 | Correct the United States assistance animal rule | `bug`, `help wanted` | |
| [TD-06](#td-06) | P2 | Add a procedure to report a vulnerability | `documentation` | |
| [TD-07](#td-07) | P2 | Add the review rules for contributors | `documentation` | |
| [TD-08](#td-08) | P2 | Protect the main branch | `enhancement` | |
| [TD-09](#td-09) | P2 | Correct the Brazil financing values | `bug` | |
| [TD-10](#td-10) | P2 | Resolve the three Brazil collection ladders | `bug`, `question` | |
| [TD-11](#td-11) | P2 | Confirm the Brazil money laundering limits | `question`, `help wanted` | |
| [TD-12](#td-12) | P2 | Correct the errors in the Brazil references | `bug` | |
| [TD-13](#td-13) | P2 | Add the process to the jurisdiction files | `documentation`, `help wanted` | |
| [TD-14](#td-14) | P2 | Replace the American examples in the Europe references | `bug` | |
| [TD-15](#td-15) | P2 | Get a signed professional review | `help wanted` | |
| [TD-16](#td-16) | P2 | Do tests of the market data collection | `help wanted` | |
| [TD-17](#td-17) | P2 | Do a test of the installation from GitHub | `documentation` | |
| [TD-18](#td-18) | P2 | Do tests of the knowledge base services | `help wanted` | |
| [TD-19](#td-19) | P2 | Do tests of the marketing tools | `help wanted` | |
| [TD-20](#td-20) | P2 | Do tests of the setup interviews | `help wanted` | |
| [TD-21](#td-21) | P3 | Define the owners and deadlines of the workflows | `enhancement` | |
| [TD-22](#td-22) | P3 | Write the text of the templates | `enhancement`, `help wanted` | |
| [TD-23](#td-23) | P3 | Add the calculation scripts | `enhancement` | |
| [TD-24](#td-24) | P3 | Complete the company standards | `documentation` | |
| [TD-25](#td-25) | P3 | Add Windows to the CI | `enhancement` | |
| [TD-26](#td-26) | P3 | Update the versions each year | `enhancement` | |

## Priority P1

### TD-01

**Repair the Python 3.9 job in the CI**

**Problem**

The job `Refuses Python 3.9` fails in the commit `df96f1a`. Ubuntu 26.04 does not supply Python 3.9. The other 12 jobs pass.

**Tasks**

1. Set the job `old-python` to `ubuntu-24.04` in [ci.yml](.github/workflows/ci.yml).
2. Commit the change.
3. Push the commit.

**Done criteria**

- All the jobs of the CI pass on the branch `main`.

### TD-02

**Examine the content package in the repository**

**Problem**

Git contains `.content-source/claude-rental-team-pt-us-europe.zip`. The file [.gitignore](.gitignore) excludes this type of file. A package can contain company context.

> **CAUTION:** Examine the file before you create a public issue. If it contains private data, do not describe the data in an issue.

**Tasks**

1. Examine all the files in the package.
2. If you find private data or keys, obey the procedure in [SECURITY.md](SECURITY.md).
3. Remove the package from Git.
4. Decide if the repository history must also lose the package.

**Done criteria**

- Git does not contain the package.
- A person recorded the result of the examination.

### TD-03

**Correct the United States money laundering rule**

**Problem**

The file `aml.md` shows the FinCEN residential real estate rule as in force. The [known issues](jurisdictions/skills/jurisdiction-lookup/references/known-issues.md) record that a court vacated it on 2026-03-19. FinCEN appealed, so the duty can return.

**Tasks**

1. Find the current status of the rule in an official source.
2. Ask a lawyer to review the result.
3. Update the known issues.
4. Request a corrected reference in the next content delivery.

**Done criteria**

- The known issues show the status, the source and the date.
- A lawyer approved the text.

### TD-04

**Correct the United States telephone consent rule**

**Problem**

The file `privacy.md` says that the TCPA makes one-to-one consent necessary. The [known issues](jurisdictions/skills/jurisdiction-lookup/references/known-issues.md) record that a court vacated this rule on 2025-01-24.

**Tasks**

1. Find the current rule in an official source.
2. Ask a lawyer to review the result.
3. Update the known issues.
4. Request a corrected reference in the next content delivery.

**Done criteria**

- The known issues show the status, the source and the date.
- A lawyer approved the text.

### TD-05

**Correct the United States assistance animal rule**

**Problem**

The file `leasing.md` uses the HUD notice FHEO-2020-01. The [known issues](jurisdictions/skills/jurisdiction-lookup/references/known-issues.md) record reports that HUD withdrew the notice.

**Tasks**

1. Confirm the withdrawal in an official source.
2. Ask a lawyer to review the state rules and local rules.
3. Update the known issues.
4. Request a corrected reference in the next content delivery.

**Done criteria**

- The known issues show an official source.
- A lawyer approved the text.

## Priority P2

### TD-06

**Add a procedure to report a vulnerability**

**Problem**

The section "Reporting a vulnerability" in [SECURITY.md](SECURITY.md) contains only `TODO`.

**Tasks**

1. Select a private channel for the reports.
2. Select the person who receives the reports.
3. Write the procedure.
4. Write the time limit for the first answer.

**Done criteria**

- A person can report a vulnerability without a public issue.

### TD-07

**Add the review rules for contributors**

**Problem**

The section "Review requirements" in [CONTRIBUTING.md](CONTRIBUTING.md) contains only `TODO`.

**Tasks**

1. Define who can approve a change.
2. Define how many approvals are necessary.
3. Define the changes that a licensed professional must review.
4. Write the rules.

**Done criteria**

- The section gives the approvers and the conditions.

### TD-08

**Protect the main branch**

**Problem**

The branch `main` has no protection. A commit can go into it before the CI passes.

**Tasks**

1. Add a protection rule for the branch `main`.
2. Make the CI jobs mandatory.
3. Decide if a pull request is necessary.
4. Update [CONTRIBUTING.md](CONTRIBUTING.md).

**Done criteria**

- GitHub blocks a merge when a CI job fails.

### TD-09

**Correct the Brazil financing values**

**Problem**

The [known issues](sales/skills/financing-simulation/references/known-issues.md) record two errors:

- The Price example shows 3,394.54. The correct value for 0.80% each month is 3,392.64.
- The calculation specification expects 3,392.64 for 10% each year. The correct value is 3,383.56.

The script and its tests use the correct values.

**Tasks**

1. Request corrected files in the next content delivery.
2. Calculate the new values again.
3. Remove the corrected points from the known issues.

**Done criteria**

- The reference, the specification and the script give the same values.

### TD-10

**Resolve the three Brazil collection ladders**

**Problem**

Three collection ladders do not agree. The [known issues](finance/skills/accounts-receivable/references/known-issues.md) give the three sources.

**Tasks**

1. Compare the three ladders.
2. Ask a lawyer to examine the notice periods.
3. Select one example ladder for the package.
4. Request corrected files in the next content delivery.

**Done criteria**

- The three sources agree, or each source shows that it is an example.
- Each company continues to confirm its own ladder.

### TD-11

**Confirm the Brazil money laundering limits**

**Problem**

The file `aml.md` gives a cash limit of R$ 100,000. The company context example gives R$ 50,000. The COFECI resolution in force is not confirmed.

**Tasks**

1. Find the legal limit in an official source.
2. Find the COFECI resolution in force.
3. Ask a lawyer to review the results.
4. Update the [known issues](jurisdictions/skills/jurisdiction-lookup/references/known-issues.md).

**Done criteria**

- The known issues show the limit, the resolution, the sources and the date.

### TD-12

**Correct the errors in the Brazil references**

**Problem**

The [content review](CONTENT-REVIEW.md) records errors from content delivery 02:

- Incorrect plugin names in five skills.
- Incorrect or unconfirmed legal citations in `owner-payouts` and `move-inspections`.
- A broken formula in the cost approach report.
- Removed sections and metadata in the new references.

**Tasks**

1. Collect the points from each file `known-issues.md`.
2. Ask a lawyer to review the legal citations.
3. Ask an accountant to review the tax citation.
4. Request corrected files in the next content delivery.

**Done criteria**

- The known issues contain no open point from content delivery 02.

### TD-13

**Add the process to the jurisdiction files**

**Problem**

The section `Process` is empty in the 16 jurisdiction files for the United States and Europe.

**Tasks**

1. Request one process for each topic in the next content delivery.
2. Do not use one generic process for all the topics.
3. Ask a licensed professional to review each process.

**Done criteria**

- Each of the 16 files has a process for its topic.

### TD-14

**Replace the American examples in the Europe references**

**Problem**

Some Europe references contain examples with United States units or rules. Their files `known-issues.md` record each case.

**Tasks**

1. Search for the cases: `git grep -l "numeric example is the United States one"`.
2. Request European examples in the next content delivery.
3. Calculate each new example again.
4. Remove the corrected points from the known issues.

**Done criteria**

- Each Europe example uses European units and rules.

### TD-15

**Get a signed professional review**

**Problem**

No review has a professional registration number. All the skills are drafts. See the [quality standard](standards/quality-standards.md).

**Tasks**

1. Select the jurisdiction for the first review.
2. Create one sub-issue for each department.
3. Complete the company questionnaire.
4. Ask a licensed professional to review the references.
5. Record the signature and the date.

**Done criteria**

- Each reviewed skill has a signed review from a licensed professional.

### TD-16

**Do tests of the market data collection**

**Problem**

No test used a real auction site, a real agency site or Supabase. No test used a scheduled task in Claude.

**Tasks**

1. Select a site with terms that permit the collection.
2. Ask a person to approve the source.
3. Do a collection with a small page limit.
4. Do a test with a Supabase project that contains no real data.
5. Do a test of a scheduled task.
6. Update the table of tests in the [plugin README](property-management/README.md).

**Done criteria**

- The README shows the result of each test.

### TD-17

**Do a test of the installation from GitHub**

**Problem**

The CI installs the plugins from the local copy. No test installs them from GitHub. The [content review](CONTENT-REVIEW.md) and the site do not show this difference.

**Tasks**

1. Add the marketplace `diegomarcello/claude-rental-team` in an empty environment.
2. Install all the plugins.
3. Record the result.
4. Update [CONTENT-REVIEW.md](CONTENT-REVIEW.md).
5. Update `docs/content/governanca.md`.
6. Run `python3 docs/build.py`.

**Done criteria**

- The documents show which installation methods have a test.

### TD-18

**Do tests of the knowledge base services**

**Problem**

Tests of Pinecone, OpenAI and Voyage AI used only a simulation. No test used ChromaDB with a token.

**Tasks**

1. Prepare test documents without real data.
2. Do a test of each service.
3. Record the versions and the results in the [plugin README](knowledge/README.md).

**Done criteria**

- The README shows the result for each service.

### TD-19

**Do tests of the marketing tools**

**Problem**

No test connected a real account of a marketing tool.

**Tasks**

1. Prepare a test account with read permission.
2. Run the command `check` for each tool.
3. Record the results in the [plugin README](marketing/README.md).

**Done criteria**

- The README shows which tools had a test with a real account.

### TD-20

**Do tests of the setup interviews**

**Problem**

No test did the interviews of `company-setup` and `brand-setup` in a conversation. Three of the five leasing skills also have no test in a conversation.

**Tasks**

1. Prepare a test company without real data.
2. Do each interview.
3. Do a test of each leasing skill.
4. Create one issue for each defect.
5. Update [CONTENT-REVIEW.md](CONTENT-REVIEW.md).

**Done criteria**

- The content review shows the result of each interview and skill.

## Priority P3

### TD-21

**Define the owners and deadlines of the workflows**

**Problem**

The six [workflows](orchestration/ORCHESTRATION.md) have no owners, deadlines, exit criteria or failure paths.

**Tasks**

1. Create one sub-issue for each workflow.
2. Define the owner of each step.
3. Define the deadline and the exit criterion.
4. Define the failure path.
5. Run `python3 docs/build.py`.

**Done criteria**

- Each step has an owner, a deadline, an exit criterion and a failure path.

### TD-22

**Write the text of the templates**

**Problem**

Many templates contain only headings. Brazil has draft text for only a part of the [inventory](templates/business-template-inventory.md).

**Tasks**

1. Create one sub-issue for each department.
2. Write the Brazil templates first.
3. Ask a licensed professional to review each legal template.
4. Update the inventory.

**Done criteria**

- The inventory shows the status of each template for each country.

### TD-23

**Add the calculation scripts**

**Problem**

Nine skills in Brazil have no calculation script. The United States and Europe have no calculation script.

**Tasks**

1. Create one sub-issue for each skill.
2. Write the calculation specification.
3. Write the script.
4. Obey the [skill authoring standard](SKILL-AUTHORING-STANDARD.md).
5. Add tests with examples that a person calculated.

**Done criteria**

- Each new script has a specification and tests.

### TD-24

**Complete the company standards**

**Problem**

The [Git workflow standard](standards/git-workflow-standards.md) is a skeleton. The review checklist in the [skill authoring standard](SKILL-AUTHORING-STANDARD.md) contains only `TODO`.

**Tasks**

1. Write the rules for branches, commits and pull requests.
2. Write the review checklist.
3. Examine the other files in `standards/` for sufficient detail.

**Done criteria**

- The two documents contain no `TODO` and no skeleton status.

### TD-25

**Add Windows to the CI**

**Problem**

No test runs on Windows. The tests change the variable `HOME`, but Python on Windows uses `USERPROFILE`.

**Tasks**

1. Change the tests to set the two variables.
2. Add `windows-latest` to the test job in [ci.yml](.github/workflows/ci.yml).
3. Repair the tests that fail.

**Done criteria**

- The tests pass on Windows.
- The tests do not write in the real user folder.

### TD-26

**Update the versions each year**

**Problem**

Python 3.12 or newer is necessary for the scripts. The CI uses fixed versions of Claude Code, Ruff, ChromaDB and pypdf.

**Tasks**

1. When Python 3.16 is available, decide the new minimum version.
2. Change the minimum version in each script.
3. Change `tests/test_python_version.py`.
4. Update the versions in [ci.yml](.github/workflows/ci.yml).
5. Update the documentation.

**Done criteria**

- The scripts, the CI and the documentation show the same versions.
