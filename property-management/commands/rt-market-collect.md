---
description: "Run the approved auction and agency sources and report new, changed and removed properties."
argument-hint: "<source id or all>"
disable-model-invocation: true
---

# /rt-market-collect

Input: `$ARGUMENTS`

## Skills

- `market-data-collect`

## Steps

1. List the sources. Run the one in the input, or all approved sources.
2. Follow the `market-data-collect` skill. Do not approve sources or destinations.
3. Do not complete missing values by guessing.

## Report format

Blocked sources and errors first, then new, changed and removed properties, then pending pages.

## Approval required

A person approves each source after reading the site's terms, and each external destination.
