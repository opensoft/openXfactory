# Complete release lists decision

Status: record
Kind: governance
Recorded: 2026-12-31 UTC

Brett Heap ratified [the release list rules](../proposal.md) for
[openXfactory PR #1431](https://github.com/opensoft/openXfactory/pull/1431) in the working session.
The decision came in two steps:

1. At 2026-12-31T01:12:52Z, for commit `210e5a927`: "ratify PR 1431 as written once every check passes".
   The documentation check failed on that commit. The draft had copied a note about an edit that was
   finished in October, and the approved documentation rules say to leave such a note out. Commit
   `f2efdea18` removes that one note and changes no rule or scenario.
2. The assistant then asked whether the ratification also covers the text without the note. At
   2026-12-31T03:53:51Z Brett Heap chose the answer "Yes, ratify when green".

## Approved inputs

- Proposal [f2efdea18ed4cef7786a87eb7c92a4c9758a8d2a](https://github.com/opensoft/openXfactory/commit/f2efdea18ed4cef7786a87eb7c92a4c9758a8d2a), tree `a9ed0c313ba6141a53add3c049aa6f85f3032c38`.
- [Nine approved files](packet.sha256) before the status and record edits. The inventory SHA-256 is `74799310042235c7ce36b705d8f3c738c102f32d017ab3951d733b5a10f242f0`.
- The condition was met. The [test suite](https://github.com/opensoft/openXfactory/actions/runs/52877716358/job/163698692486) passed on that commit at 2026-12-31T02:19:27Z, and so did every other GitHub check.

## Scope

The decision covers the five new and five changed requirements in the five requirement files, and the
[design](../design.md). That includes the new sources file, `contracts/release-sources.yaml`.

Earlier, at 2026-12-31T01:03:24Z, Brett Heap decided that a change to a newly listed file between two
releases is only noted. The approved text already includes that.

It does not cover these points:

- Building the change. A Speckit feature owns that work, and nothing has been built yet.
- The contract release that the change must land with.
- Moving any contract. Each move needs its own proposal and approval.
- The other follow-up changes: the checks and the memory gateway trial.
- Merging this pull request. That is a separate decision.

## Review

An independent AI reviewer read the draft twice. The first round gave 28 findings, two of which
blocked it. The second round gave eight smaller ones. All were fixed. The fixes for the last eight,
and the removal of the old note, were checked only by their author and the automatic checks. Codex
found no major issues in the approved commit.

The complete list was tried with a prototype. The real `build`, `verify-commit`, `verify-promotion`
and `verify-tag` commands do not follow these rules yet.

To check the approved inputs from the repository root, run

```sh
set -eu
rev=f2efdea18ed4cef7786a87eb7c92a4c9758a8d2a
file=openspec/changes/list-every-contract-in-releases/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = a9ed0c313ba6141a53add3c049aa6f85f3032c38
test "$(sha256sum "$file" | cut -d' ' -f1)" = 74799310042235c7ce36b705d8f3c738c102f32d017ab3951d733b5a10f242f0
test "$(wc -l < "$file")" -eq 9
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
