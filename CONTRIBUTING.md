# Contributing

1. Create a branch.
2. Follow [CONVENTIONS.md](CONVENTIONS.md) and the [skill authoring standard](SKILL-AUTHORING-STANDARD.md).
3. Update the documentation that the change affects: the plugin README, [INSTALLATION.md](INSTALLATION.md), [CHANGELOG.md](CHANGELOG.md) and the site text in `docs/content/`.
4. Build and test:

```bash
python3 docs/build.py
python3 -m unittest discover -s tests
claude plugin validate <folder>
```

   Use Python 3.14.5 or newer, or 3.13.14 or a later 3.13, so that no collection test is skipped.

5. Open a pull request and wait for the checks of [ci.yml](.github/workflows/ci.yml) to pass.

Never include client, tenant, owner, employee or financial data, not even in examples or tests.

## Review requirements

TODO

## Legal and tax content review

No skill reaches `confidence: verified` without signed review by a professional licensed in that jurisdiction and a completed company questionnaire ([quality standard](standards/quality-standards.md)). Reference files keep the content as delivered; record problems in `references/known-issues.md`.
