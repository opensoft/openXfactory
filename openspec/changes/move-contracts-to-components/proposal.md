---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory
target_release: implemented (rules only, each move is released separately)
sequenced_after: [give-omnigate-its-own-triad, qualify-avatar-live-voice]
---

# Move contracts to the components that own their subject

## Why

xMind, xMesh, xMuscle and omniGate now have their own repositories, but the contracts for their
subjects still live in openXfactory. The [component split](../split-factory-components/design.md)
keeps them here on purpose. So a change to the memory gateway, for example, is written in one
repository and built in another.

The owner asked on 2026-12-29 for the rule changes that would let nine groups move. This change is
those rules. **It moves nothing.** Each move needs its own approval.

## What Changes

- **Each contract family gets one home.** Its contracts, examples, specs, checker and tests move
  together to the component that owns the subject.
- **openXfactory publishes one tested set.** Each release lists the exact component versions that
  were tested together. A factory still follows one release, not five.
- **A component cannot lower its own bar.** openXfactory keeps a list of the cases each family must
  pass, and the owner approves any loosening.
- **Factories change their paths once.** Old locations keep working until `contract-v5.0`, which
  removes all of them together.

| Group | New home | Files |
| --- | --- | --- |
| Review councils | openXmind | 382 |
| Hermes contracts | openXmind | 306 |
| Learning records | openXmind | 105 |
| Intent checks | openXmind | 75 |
| Avatar | openXmesh | 174 |
| Memory gateway | openXmesh | 48 |
| Omnigent contracts | openXmuscle | 26 |
| Ring rules | omniGate, already ratified | 246, of which the shared examples stay |
| Headless profile | Split by part | 97, of which the combined test stays |

Files were counted by name at `8669fb599`: contracts, examples, canonical specs, scripts and tests.

Two groups cannot move completely. The shared ring examples judge omniGate from outside, and the
combined headless test covers several components at once. Both only work if they stay outside the
components they test.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains the rules for
  moving a family, the tested set, the outside check and the old locations.
- [`shared-contract-ownership`](specs/shared-contract-ownership/spec.md) lets a component be the
  home of a shared contract, and says when avatar ownership changes.
- [`repo-boundary-governance`](specs/repo-boundary-governance/spec.md) says who the avatar client
  names as contract owner after the move.
- [`neutral-product-pin`](specs/neutral-product-pin/spec.md) lets a component keep a checked copy
  of each shared contract that its families need. The limit today is one.

## Impact

- **openXfactory** keeps the shared contracts, the merge and authority policy, the release tools and
  the tested set. About 120 other files here name one of the groups and need checking.
- **Domain factories** do nothing until they upgrade to `contract-v5.0`. Then some paths change, and
  their checkout of openXfactory must include the components.
- **Components** gain contract releases and take on the review work for them.
- **Each contract change** takes one more step: release it in the component, then select it here.

This change does not turn openXfactory into a Triad. That needs its own proposal, and the
[design](design.md#release-everything-breaking-at-once) explains why both should land in the same
breaking release.
