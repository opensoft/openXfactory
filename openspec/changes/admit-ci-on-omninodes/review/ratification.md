# Owner decision: approved CI on omniNodes

Status: record
Kind: governance
Recorded: 2026-12-29 UTC

Brett Heap ratified [admit-ci-on-omninodes](../proposal.md) in the working session for
[PR #1413](https://github.com/opensoft/openXfactory/pull/1413). Earlier that day Brett had approved
the wording. The instruction, in full:

> Do step 3, then stop: Ratify the rule change in openXfactory PR 1413 at commit 7510684ad

## What the decision covers

- Machines recorded as omniNodes may run CI that the Foundry owner has approved in omniGate.
- A factory's pool service may create one-job runner registrations for its own pool.

It amends one requirement in each of two ratified changes. Brett Heap ratified both of those too:

| Change | Requirement |
| --- | --- |
| [Clearing boundary](../../add-clearing-dispatch-boundary/specs/clearing-dispatch-boundary/spec.md) | The clearing repository is the single door to a governed execution host |
| [Enrollment broker](../../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md) | Token-minting authority is held only by the broker |

All their ratified text stays, apart from one scenario that now names the exception. Governed
execution hosts and enrolled workers keep the rules they have.

## What it does not cover

It converts no machine, creates no GitHub App, approves no CI and issues no lease. Building the
behavior, publishing the contract guide and merging this pull request remain separate steps. The
[tasks](../tasks.md) list what is left.

## Approved inputs

- Revision [7510684ada6481aa40f85e829413451bbef0962c](https://github.com/opensoft/openXfactory/commit/7510684ada6481aa40f85e829413451bbef0962c)
- Git tree `35db13b0233333a36ac365883f2ebe9e74249ab8`
- [Six-file inventory](packet.sha256) with SHA-256 `83bc491b7e0513d204036bee5f0303288143d9bc9319ccb5171e4ae7ee47588a`

The inventory identifies the files before the status edits. To check it from the repository root, run

```sh
set -eu
rev=7510684ada6481aa40f85e829413451bbef0962c
inventory=openspec/changes/admit-ci-on-omninodes/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = 35db13b0233333a36ac365883f2ebe9e74249ab8
test "$(sha256sum "$inventory" | cut -d' ' -f1)" = 83bc491b7e0513d204036bee5f0303288143d9bc9319ccb5171e4ae7ee47588a
test "$(wc -l < "$inventory")" -eq 6
while read -r digest file; do
    test "$(git show "$rev:$file" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$inventory"
```
