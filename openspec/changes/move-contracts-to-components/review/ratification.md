# Contract move rules decision

Status: record
Kind: governance
Recorded: 2026-12-30 UTC

Brett Heap ratified [the contract move rules](../design.md) for
[openXfactory PR #1421](https://github.com/opensoft/openXfactory/pull/1421)
in the working session, at 2026-12-30T12:47:26Z:

> ratify PR 1421 as written once the test suite passes

The message before it said that ratifying the rules as written would include avatar going to
openXmesh and the learning records to openXmind.

## Approved inputs

- Proposal [14f4ba230b68fad2213b31cfe725fe9e4e2c98c2](https://github.com/opensoft/openXfactory/commit/14f4ba230b68fad2213b31cfe725fe9e4e2c98c2), tree `579600cb9cfa7483ca8bbed8745c9f15a64a4609`.
- [Eight approved files](packet.sha256) before the status and record edits. The inventory SHA-256 is `f3630604d018b012855be64aa1810e5d286b92f903e1315f6530ddd7728b96ba`.
- The condition was met. The [test suite](https://github.com/opensoft/openXfactory/actions/runs/52694836023/job/163080168597) passed on that commit at 2026-12-30T07:43:27Z, and so did every other GitHub check.

## Scope

The decision covers the rules in the four requirement files and the home of each group. That
answers the open question in the design about avatar and the learning records.

"As written" also keeps the strict approval rule: the owner approves every weaker rule in a moved
family, and most new optional fields.

It does not cover these points:

- Moving any contract. Each move needs its own proposal and approval.
- The work that comes before the first move: the release rules, the checks, and the protection of
  the component repositories. Each is a separate change.
- The [destination map](../../../../specs/055-shared-file-finder/destination-map.md) and the
  [finder plan](../../../../specs/055-shared-file-finder/plan.md). They are still draft plans and
  approve nothing.
- Turning openXfactory into a Triad, creating a repository, or cutting a release.
- Merging this pull request.

## Review

An independent AI reviewer read the draft and reported 26 findings. All of them were fixed, and the
same reviewer checked the result twice before calling it ready for this decision. The last four
wording fixes used the reviewer's own suggestions and were checked only by their author.

To check the approved inputs from the repository root, run

```sh
set -eu
rev=14f4ba230b68fad2213b31cfe725fe9e4e2c98c2
file=openspec/changes/move-contracts-to-components/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = 579600cb9cfa7483ca8bbed8745c9f15a64a4609
test "$(sha256sum "$file" | cut -d' ' -f1)" = f3630604d018b012855be64aa1810e5d286b92f903e1315f6530ddd7728b96ba
test "$(wc -l < "$file")" -eq 8
while read -r digest path; do
    test "$(git show "$rev:$path" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$file"
```
