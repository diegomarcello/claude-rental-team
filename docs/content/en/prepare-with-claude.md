# Prepare with Claude

An instruction file for Claude to check the environment and prepare the company folder, in the desktop app, before the [company setup](getting-started.md#2-set-up-the-company). It works for anyone who will use the plugins.

**[Download the preparation file](../assets/preparation-claude.txt)**

> **Not tested in Cowork yet.** Check what Claude reports. The programs may run in an isolated environment, with a different Python version from the one installed on the computer.

> **Cost notice.** Using Claude consumes your plan and can create charges. Before you attach the file, [set a spending limit](getting-started.md#costs-and-spending-limit): plan usage only, or a cap such as US$ 20 per month.

## What you do

Claude does not click the app screens by itself in this preparation. These steps are yours:

1. Install the Claude desktop app and sign in with a paid plan.
2. In **Customize**, **Plugins**, click **Add**, **Add marketplace** and **Add from a repository**, and enter `diegomarcello/claude-rental-team`.
3. Add `rt-executive`, `rt-jurisdictions` and the departments you use.
4. Create a folder for the company.
5. Open Cowork, select that folder and attach the downloaded file.
6. Send the message below and, when asked, say which spending limit you set.

```
Follow the instructions in the attached file to prepare my folder.
```

## What Claude does

| Step | What it checks or prepares |
|---|---|
| Spending limit | Shows the cost notice and asks for your choice before continuing. It cannot check the setting |
| Folder | Whether a company folder is selected and whether a `company-context.md` already exists |
| Plugins | Which are available and which are missing for your type of operation |
| Python | Whether the version meets the programs' needs |
| Calculation | A test with fictitious data, if `rt-finance` is installed |
| Data protection | The `.gitignore` lines, with your authorization |
| Summary | What is ready, what is missing and the next step |

The instructions tell Claude to ask for authorization before creating or changing files, not to install programs and not to ask for passwords, keys or personal data. These are instructions to the model: read the app's permission requests before you accept.

## Check the test

In the calculation test, with a rent of R$ 2,500.00 and ten days late, the expected result is **R$ 2,558.33**. Claude must show the program's output. If it gives the value without running the program, treat the test as not done.

## After the preparation

```
/rt-executive:company-setup
```

The setup asks about the company's decisions. See the items in [Getting started](getting-started.md#2-set-up-the-company).
