# Feature 054 · Factory component assembly

Status: draft
Kind: spec
Branch: `054-factory-component-assembly`

[Owner decision](../../openspec/changes/split-factory-components/review/ratification.md)

## User scenarios and testing

### US1 · Reproduce the stack (P1)

A contributor can check out the reference stack with public components.
A valid xMuscle checkout includes the selected Foundry. An uninitialized
mount fails even when a sibling clone exists. Other existing projects
keep their current pins.

### US2 · Reject inconsistent selections (P1)

A reviewer can identify an unexpected submodule, foreign leg, stale digest,
dirty checkout or unrecorded selection. A fully repinned leaf containing
a second component fails validation even if its own digest is correct.

### US3 · Upgrade or restore independently (P2)

A maintainer selects a new child through a parent change. Changes to a
remote branch have no effect on old checkouts. Reverting the full parent
selection restores the prior nested tree. Domains retain their contracts.

## Requirements

- FR-01 Select only direct public assemblies, in order of admission. Each
  selection records an exact gitlink, HTTPS URL, immutable pin and tree digest.
- FR-02 Resolve the Foundry only through xMuscle. Verify assembly identities,
  their two leg selections and the absence of additional mounts on all leaves.
- FR-03 Refuse mismatches and missing input with an actionable path. Never
  resolve via a sibling clone, a mutable reference or a private fallback.
- FR-04 Check integrity before using selected validators. Preserve their
  shape, manifest, workflow-reference and pin checks.
- FR-05 Require a separate review for each adoption and a reproducible
  restore path. Keep operational actions and domain updates separate.

## Success criteria

1. All four assemblies and eight leaves resolve from the three direct pins.
2. A missing mount, changed digest, extra edge and wrong identity each fail.
3. Reverting an upgrade restores the exact original tree. No original gitlink
   or domain contract changes as a side effect.

## Assumptions

Public bootstrap content is sufficient for packaging qualification. Runtime
parity and API migration require dedicated evidence before any path retires.
