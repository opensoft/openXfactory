# omniGate Triad decision

Status: record
Kind: governance
Recorded: 2026-12-29 UTC

Brett Heap ratified [the omniGate Triad](../design.md) for
[openXfactory PR #1414](https://github.com/opensoft/openXfactory/pull/1414)
in the working session, shortly before 2026-12-29T19:24:56Z, by choosing this option:

> Ratify it. Once its checks pass, I record your approval as it stands. No repositories yet

"I" is Claude, which wrote the option and this record.

## Approved inputs

- Proposal [92907bb20693649a062728f33d3befa9f56b0216](https://github.com/opensoft/openXfactory/commit/92907bb20693649a062728f33d3befa9f56b0216), tree `aeabea9bcc68739e4a353c20a5aa9d3ccf0e2da8`.
- [Six approved files](packet.sha256) before the status and record edits. The inventory SHA-256 is `2bdfb81c8ba8afe9d2838609e7b372ca3931039fa703602a9c9a1b12c490f9e6`.
- All GitHub checks on that commit passed, required ones included. The last required check was the [test suite](https://github.com/opensoft/openXfactory/actions/runs/52595776702/job/162748790256), at 2026-12-29T20:23:58Z.

## Scope

The decision covers the place of omniGate, its published interface, the three testing rules
and the rule that every factory uses the same omniGate code.

It does not cover these points:

- Creating the three public repositories. The owner approved that separately, as described below.
- The wording of the two Foundry drafts, which are not ratified.
- Where the machine-side program's code lives.
- Selecting omniGate in any repository, moving code, or deploying a service.
- The approval and the checks that GitHub requires before this pull request is merged.

## Creating the repositories

Asked "Should I create the three public omniGate repositories now?", Brett Heap answered:

> Create them now

The question said that the last check on the approved commit was still running and that this
record would note the early start. Task 1.5 asks for this record first, so the owner's answer
changed that order. The repositories were created on 2026-12-29 between 19:55:43 and 19:56:22 UTC
with the pinned generator [openRepoShape `472b3914`](https://github.com/opensoft/openRepoShape/commit/472b3914883bd11bbff3a3ff3efa3125e36191e8).

| Repository | First commit |
| --- | --- |
| [omniGate](https://github.com/opensoft/omniGate) | `ea6156751a2c6cfe2b92a8fa13f44d5183d58992` |
| [omniGate-spec](https://github.com/opensoft/omniGate-spec) | `5ad9553930297177a1a6439aa3762639b2825c67` |
| [omniGate-code](https://github.com/opensoft/omniGate-code) | `0cbb4a061e9bdeeec72a8153ffbe86327843fb0e` |

The naming, manifest and pin checks passed in a fresh checkout and in the
[first run on GitHub](https://github.com/opensoft/omniGate/actions/runs/52601877859). At that
point they held only the generated starting files. No code was moved.

## Review

An independent AI reviewer read the draft three times, and its findings were fixed before
this decision. The last small fixes were checked by their author. Codex then reviewed the
approved commit and [reported no major issues](https://github.com/opensoft/openXfactory/pull/1414#issuecomment-8197191262).

To check the approved inputs from the repository root, run

```sh
set -eu
rev=92907bb20693649a062728f33d3befa9f56b0216
file=openspec/changes/give-omnigate-its-own-triad/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = aeabea9bcc68739e4a353c20a5aa9d3ccf0e2da8
test "$(sha256sum "$file" | cut -d' ' -f1)" = 2bdfb81c8ba8afe9d2838609e7b372ca3931039fa703602a9c9a1b12c490f9e6
test "$(wc -l < "$file")" -eq 6
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
