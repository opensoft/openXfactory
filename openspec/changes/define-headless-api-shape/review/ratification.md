# Headless API shape decision

Status: record
Kind: governance
Recorded: 2026-12-30 UTC

Brett Heap ratified [the headless API shape](../design.md) in the working session on 30 December 2026. The question was "What should happen to the corrected draft next?" Brett chose this option:

> Approve as revised. I record your approval with all four recommendations, locally. No code or push

"I" is Claude, which wrote the option and this record.

## Approved revision

| Item | Value |
| --- | --- |
| Commit | `7e1e4969e3002870a889cd56ecba83fbd7d04e84` |
| Change folder at that commit | Git tree `8d46c4b557ca27d3a7ebb85183aa7caa9d4c1a63` |
| Branch | `openspec/define-headless-api-shape`, local and not pushed when this was recorded |

## Decisions

1. **Commands:** one route for every action.
2. **First new build:** openXfactory's control API, as its own change, with codeXfactory as the proof on real use.
3. **States and codes:** the eight states, nine reasons and twelve base codes, which domains extend.
4. **Timing:** start now, although no factory uses the headless profile yet. The [work paused on 27 December 2026](https://github.com/opensoft/openXfactory/pull/1399) stays paused.

## What this doesn't allow

It allows no code, push, pull request, merge or deployment. Each needs a separate go-ahead. The control API and every domain's adoption need their own changes and decisions. Nothing becomes mandatory.

## Known when approved

An independent AI reviewer found 22 problems in the first draft. The approved revision addresses them. The reviewer had not checked those corrections, and Brett Heap was told so before deciding.

Four tests of the sequencing ledger failed, because its row for this change needs a pull request number (task 1.3).

## Edits made with this record

The status lines of the proposal and design, the design's list of owner decisions, the origin entry and task 1.2 now show this decision. The requirements are unchanged.

Later the same day, the modified requirement in `factory-api-first` gained the line that this repository's checks expect. It names the open change that the requirement comes from. No rule or scenario changed.
