---
description: "Review published and approved marketing content: what must be taken down, updated, renewed or approved."
argument-hint: "<days ahead or property reference and event>"
disable-model-invocation: true
---

# /rt-content-review

Input: `$ARGUMENTS`

## Skills

- `content-maintenance`

## Steps

1. If the input names a property and an event, show what the property command would affect and confirm before running it.
2. Run the `content-maintenance` routine, using a number in the input as the horizon in days.
3. Do not guess dates, prices or availability.

## Report format

Urgent items first, then the others by group, each with its id, where it is online and the next action.

## Approval required

Name the person who approves content in the brand profile. Nothing is published, removed or sent by this command.
