---
Status: draft
Authored: 2026-12-28
Kind: governance
code_surface: none (this change adds requirement text only; openXmind, Hermes and each caller build the behavior under their own changes)
target_release: implemented (no contract bundle is cut)
sequenced_after: []
---

# Make xMind's approval service replaceable

## Why

xMind needs one service that applies policy, records approvals and hands out approved
jobs. **Hermes** does this today. Callers use Hermes's own API, so replacing it would mean
changing every caller and working out how to move its records.

Much of the groundwork exists. The [runtime contracts](../../../contracts/hermes-runtime/README.md)
already publish the format of approvals, grants, artifacts and their history. No rule says
how another service takes over.

## What Changes

An **approval service adapter** gives callers one fixed set of operations. Each approval
service supplies its own adapter. Hermes would supply the first.

| | Today | Proposed |
| --- | --- | --- |
| What callers use | Hermes's API | The shared operations |
| What a new service must do | Not defined | Pass the shared tests and a trial |
| Where records live | In Hermes's database | Still in the active service, with a complete export at any time |
| Who is in charge | Hermes, by assumption | One recorded active service |
| Going back | Not defined | The same steps in reverse |

- **One service decides at a time.** Callers refuse a decision from any other.
- **Records move unchanged.** Their identifiers, times and digests stay the same.
- **No answer means no approval.** That holds during a change of service too.
- **One human step.** The owner approves each change of service. The checks, trial and
  move run by themselves and stop if anything fails.

## Capabilities

### New Capabilities

- [`approval-service-adapter`](specs/approval-service-adapter/spec.md) sets the shared
  operations, the tests a service must pass and how one service replaces another.

### Modified Capabilities

None.

## Impact

- **Hermes keeps working as it does now.** Its first adapter puts the shared operations in
  front of its current API.
- **Contract names stay.** Many released files have "Hermes" in their name. They keep it
  until a major release. New text here says "approval service".
- **Some records need a shared format first.** Hermes keeps a few, such as manager reviews
  and council records, in its own tables.
- **Callers** move to the shared operations one at a time. omniGate starts with them, so it
  never depends on Hermes itself.
- **`run-council-reviews-as-foundry-jobs`** covers the AI reviewers. The two drafts can land
  in either order. Where it says Hermes, it means the active approval service.

This draft chooses no replacement and changes no running service. See the
[design](design.md) and [tasks](tasks.md).
