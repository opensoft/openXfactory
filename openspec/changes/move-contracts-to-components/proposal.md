---
Status: ratified
Ratified: 2026-12-30 by Brett Heap at 14f4ba230 (review/ratification.md)
Authored: 2026-12-29
Kind: governance
code_surface: none (This packet sets the rules for moving contract families. The checks, the release rules and each move are separate changes.)
target_release: implemented (The rules take effect when they are approved. Each later change owns its own release.)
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
- **openXfactory publishes one tested set.** Each release lists every contract file and the exact
  component version that holds it. A consumer still follows one release.
- **A component cannot lower its own bar.** openXfactory keeps and runs a list of the cases each
  family must pass. The owner approves any weaker rule, even when every case still passes.
- **No move starts early.** The new repository must be as well protected as this one, and the
  checker must give the same output there.
- **Old paths and commands keep working** until a breaking release that the owner chooses.

| Group | New home | Files |
| --- | --- | --- |
| Review councils | openXmind | 382 |
| Hermes contracts | openXmind | 306, less the few that several components use |
| Learning records | openXmind | 94 |
| Intent checks | openXmind | 75 |
| Avatar | openXmesh | 174 |
| Memory gateway | openXmesh | 49 |
| Omnigent contracts | openXmuscle | 26 |
| Ring rules | Follow their [own ratified change](../give-omnigate-its-own-triad/proposal.md) | 246, of which 205 are shared data that stays |
| Headless profile | Stays, except parts about one component | 97 |

Files were counted by name at `8669fb599`: contracts, examples, canonical specs, scripts and tests.
Each move proposal will list its exact files.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains the rules for
  moving a family, being ready, landing and undoing a move, the tested set, the outside check and
  the old locations.
- [`shared-contract-ownership`](specs/shared-contract-ownership/spec.md) lets a component be the
  home of a shared contract, and says when avatar ownership changes.
- [`repo-boundary-governance`](specs/repo-boundary-governance/spec.md) says who the avatar client
  names as contract owner after the move, and that moving the Omnigent contracts is not a rename.
- [`neutral-product-pin`](specs/neutral-product-pin/spec.md) lets a component keep a checked copy
  of each shared contract and shared checker module that its families need. The limit today is one
  contract.

## Impact

- **openXfactory** keeps the shared contracts, the merge and authority policy, the release tools and
  the tested set. Before the first move it also needs new release rules, in a separate change.
- **Consumers**, meaning domain factories and install repositories, change nothing until they
  upgrade to the breaking release. Then some paths change, and their checkout of openXfactory must
  include the components.
- **Component repositories** need code owners and required checks. None of them has either today.
- **Each contract change** takes one more step: release it in the component, then select it here.
- **The owner** approves every weaker rule, and most new optional fields.

This change does not turn openXfactory into a Triad. That needs its own proposal, and the
[design](design.md#release-breaking-changes-together) explains why both should land in the same
breaking release.
