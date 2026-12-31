# Review and handoff

## 1. Review the rules

- [x] 1.1 Confirm the home of each group, especially avatar and the learning records.
- [x] 1.2 Compare every modified requirement with its current text. Confirm that no ratified sentence or scenario is lost.
- [x] 1.3 Validate the packet with the pinned OpenSpec tool. When a pull request exists, add the `README.md` record and generate the sequencing ledger row with its real number.
- [x] 1.4 Record the [owner's decision](review/ratification.md) on the exact revision. Move nothing before then.

## 2. Hand off

Each of these is a separate change with its own approval and its own tasks. A task here is done when
that change exists and links back to this one.

- [x] 2.1 [Propose](../separate-shared-contract-tools/proposal.md) separating the shared file reader, the release tool and the list of supported factories from the Hermes package, and registering the shared code that checkers need. The list itself is separated in a later change, before the Hermes move, as the owner [decided](../separate-shared-contract-tools/proposal.md#decided-by-the-owner).
- [x] 2.2 [Propose](../list-every-contract-in-releases/proposal.md) the release rules for the tested set: the versioning policy, the release inventory schema and the three canonical requirements that [the rules](specs/factory-component-assembly/spec.md) name.
- [x] 2.3 [Propose](../check-contract-moves/proposal.md) the checks: the minimum lists, the comparison of old and new copies, the list of changed rules and the check for complete file lists.
- [ ] 2.4 Propose the memory gateway move as the trial, with its file list. Include the protection of the openXmesh repositories.

The later moves, the Triad shape and the breaking release follow the trial. Each needs its own
proposal, in the order in the [design](design.md#move-in-this-order).
