# Decision on the follow-up to the API shape

Status: record
Kind: governance
Recorded: 2026-12-31 UTC

Brett Heap ratified [this change](../design.md) in the working session on 30 December 2026. The question was "Do you ratify the four decisions in the API follow-up, openXfactory PR 1432?" Brett chose this option:

> Ratify all four

Claude wrote the option and this record. The option was explained as: "I record your yes to the exact text in the PR. Nothing is merged."

## Approved revision

| Item | Value |
| --- | --- |
| Commit | `3c99657e1773c41ba6b5e432fe0a9b28df005199` |
| Change folder at that commit | Git tree `cf37f059e42db9aaa6d0f33df33acef2de60f290` |
| Branch | `openspec/extend-headless-api-shape`, pushed as [PR 1432](https://github.com/opensoft/openXfactory/pull/1432) |

## Decisions

1. **Version:** this exact text is part of version 1 of the shape, although it changes the meaning of two rules.
2. **Build:** the feature that builds the shape includes these rules from the start.
3. **Busy replies:** a busy reply may hint at hidden work. It doesn't tell whose work it is or what for, unless the caller may see that.
4. **Uncertain work:** a domain with private records always names somebody who can close uncertain work after a consent ends. That person still sees that one operation.

## What this doesn't allow

It allows no merge, release or deployment. Every domain's adoption stays its own decision. Nothing becomes mandatory.

## Known when approved

A separate AI reviewer read the draft in three rounds. The last round found nothing that blocks. Two small wording changes made after it had not been reviewed, and Brett Heap was told so before deciding.

The full test suite had not been run locally. The checks on the pull request had not all finished.

## Edits made with this record

- The status lines of the proposal and design, the origin entry, task 1.2 and the README record show this decision.
- The design's list of owner decisions says that all four were accepted, and where the fourth came from.
- The proposal says that the feature that builds the shape includes these rules, as decided.

The requirements are unchanged.
