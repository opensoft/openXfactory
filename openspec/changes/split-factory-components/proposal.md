---
Status: ratified
Ratified: 2026-12-27 by Brett Heap at 332537011 (review/ratification.md)
Authored: 2026-12-27
Kind: governance
code_surface: openxFactory
target_release: implemented (staged assembly consumption after review)
---

# Develop the Foundry and the three factory components independently

## Why

A Foundry fix should be testable and releasable without moving every factory.
Each consuming assembly needs to select an exact tested revision and be able
to restore its previous selection.

## What Changes

- Keep the existing xFactory aggregation and the openXfactory reference stack.
  Keep shared contracts, release compatibility, policy and conformance here.
- Establish four independently versioned public Triads. Mount the assembly
  roots for xMind, xMesh and xMuscle under `components/` here. Only xMuscle
  mounts the Foundry. Each root owns exactly its own spec and code legs.
- Start with an offline Foundry release and prove recursive checkout, independent
  development, a staged upgrade and rollback. Introduce xMuscle next, followed
  by xMesh and xMind. Track [each step and its stop conditions](design.md).
- Preserve public paths and the current consumer contract. Keep domain checks
  in their own environment. Separate any subsequent domain reorganization,
  contract migration, aggregation advance and live deployment into their own
  decisions.

## Capabilities

### New Capabilities

- `factory-component-assembly` covers component ownership, nested product
  dependencies, public input selection, compatibility and reversible adoption.

### Modified Capabilities

None. Apply the existing project-repo-schema, repo-boundary-governance and
neutral-product-pin requirements. No change to their authority or exceptions.

## Impact

This change concerns the packaging of shared implementation and the checks
on the consuming assemblies. It proposes new gitlinks, product pins, component
tests and CI review routing. It does not transfer install operations, dispatch,
credentials or private history. No versioned contract path moves in the pilot.
The [public scaffolds and offline exercise](review/qualification.md) are complete.
The [owner decision](review/ratification.md) covers the layout and the Foundry mount.
Reference stack pins require separate review.
