# Move checks decision

Status: record
Kind: governance
Recorded: 2026-12-31 UTC

Brett Heap ratified [the move checks](../proposal.md) for
[openXfactory PR #1434](https://github.com/opensoft/openXfactory/pull/1434) in the working session, at
2026-12-31T21:04:11Z, by choosing the answer "Ratify when clean". The question was: "Should I ratify
PR 1434 once its checks pass and the new Codex review finds nothing?" The assistant that asked it had
explained the answer as recording the owner's approval of the text as it stood, without merging.

## Approved inputs

- Proposal [121948197681b3d023fb1161e0953f1ebad6285e](https://github.com/opensoft/openXfactory/commit/121948197681b3d023fb1161e0953f1ebad6285e), tree `5dbdcd2e1e4a6997b33d022ad308035141a341c0`.
- [Five approved files](packet.sha256) before the status and record edits. The inventory SHA-256 is `df6edce5cc140bce6b4b91b6c8b053df9d69fc199ac9288876f1db7ad8be31d2`.
- Both conditions were met. The [test suite](https://github.com/opensoft/openXfactory/actions/runs/53037898469/job/164230044404) passed on that commit at 2026-12-31T22:08:23Z, and so did every other GitHub check. [Codex](https://github.com/opensoft/openXfactory/pull/1434#issuecomment-8265396773) reviewed the same commit and found no major issues.

## Scope

The decision covers the five new requirements and the changed one in the
[requirement file](../specs/factory-component-assembly/spec.md), and the [design](../design.md). The
changed requirement keeps its approved text and gains two exceptions: examples that are not judged, and
fixtures whose checker stays in openXfactory.

Earlier, at 2026-12-31T20:50:34Z, Brett Heap decided that an example that nothing tests today is listed
openly as not judged. The approved text already includes that.

It does not cover these points:

- Building the checks. A Speckit feature owns that work, and nothing has been built yet.
- The contract release that the change must land with.
- Making `factory-components` a required check on `main`.
- Moving any contract. Each move needs its own proposal and approval, and that proposal names each
  example that is not judged.
- The memory gateway trial, which is the last follow-up change.
- Merging this pull request. That is a separate decision.

## Review

An independent AI reviewer read the draft three times. The first round gave 17 findings, five of which
blocked it. The second round found one more blocker and some smaller gaps. The third round gave four
small ones. All were fixed. The last four fixes used the reviewer's wording, and that reviewer did not
read them again. Codex then found that the draft refused a difference that the approved rules let the
owner approve. That was fixed in the approved commit.

The measurements in the proposal and the design come from trial scripts. The checks themselves do not
exist yet.

To check the approved inputs from the repository root, run

```sh
set -eu
rev=121948197681b3d023fb1161e0953f1ebad6285e
file=openspec/changes/check-contract-moves/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = 5dbdcd2e1e4a6997b33d022ad308035141a341c0
test "$(sha256sum "$file" | cut -d' ' -f1)" = df6edce5cc140bce6b4b91b6c8b053df9d69fc199ac9288876f1db7ad8be31d2
test "$(wc -l < "$file")" -eq 5
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
