# Shared contract tools decision

Status: record
Kind: governance
Recorded: 2026-12-30 UTC

Brett Heap ratified [the separation of the shared contract tools](../proposal.md) for
[openXfactory PR #1424](https://github.com/opensoft/openXfactory/pull/1424)
in the working session, at 2026-12-30T16:14:54Z, by choosing this answer:

> Ratify when green
> Once every check passes, I record your approval of the text as written. I don't merge

"I" in the answer is the assistant that offered it. The message before it said that ratifying would
also approve the two folder names and the list of 15 files to register.

## Approved inputs

- Proposal [7ab8aa04090e779e2d8a796d5efe08916447a368](https://github.com/opensoft/openXfactory/commit/7ab8aa04090e779e2d8a796d5efe08916447a368), tree `18639a41a69605ce2d0aa7043800e2fd68bd99bc`.
- [Six approved files](packet.sha256) before the status and record edits. The inventory SHA-256 is `2e9cf4a6f118c717ca50a41893eda5f1f8bff2a365c44df05e51cce92e4fac42`.
- The condition was met. The [test suite](https://github.com/opensoft/openXfactory/actions/runs/52784029599/job/163380177610) passed on that commit at 2026-12-30T16:44:15Z, and so did every other GitHub check.

## Scope

The decision covers the rules in the two requirement files, the folders `scripts/contract_files/`
and `scripts/contract_release/`, and the 15 files in the [design](../design.md#register-these-files).

Earlier the same day, at 2026-12-30T15:43:59Z, Brett Heap decided that the supported factories list
waits until before the Hermes move. The approved text already includes that.

It does not cover these points:

- Building the change. A Speckit feature owns that work, and nothing has been built yet.
- The contract release that the change must land with, and the planned removal of the old names.
- Moving any contract. Each move needs its own proposal and approval.
- The other follow-up changes: the release rules, the checks and the memory gateway trial.

Merging this pull request is a separate decision. Brett Heap made it at 2026-12-30T16:37:43Z: "merge PR 1424
when green".

## Review

An independent AI reviewer read the draft three times and found it not ready twice. Every finding
was fixed. The third time, the reviewer called it ready once two wording fixes were made. Those
fixes followed the reviewer's suggestions and were checked only by their author, as were the later
edits that recorded the decision on the supported factories list.

The PostgreSQL tests have not been run for this change, and the new options of the release command
do not exist yet. The approved text says both.

To check the approved inputs from the repository root, run

```sh
set -eu
rev=7ab8aa04090e779e2d8a796d5efe08916447a368
file=openspec/changes/separate-shared-contract-tools/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = 18639a41a69605ce2d0aa7043800e2fd68bd99bc
test "$(sha256sum "$file" | cut -d' ' -f1)" = 2e9cf4a6f118c717ca50a41893eda5f1f8bff2a365c44df05e51cce92e4fac42
test "$(wc -l < "$file")" -eq 6
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
