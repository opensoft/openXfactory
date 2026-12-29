# Feature 054 implementation plan

Status: draft
Kind: plan

## Summary

Admit xMuscle with the Foundry first, then xMesh and xMind in separate
commits. Keep every other gitlink intact. No released contract moves.

## Technical context

Use Python 3.12, Git and the existing locked PyYAML dependency. Compute
sorted-ls-tree-r-v1 from the selected commit. Run the existing component
checks with explicit nested paths. CI initializes only the public components.
Use a read-only job without persisted checkout credentials.

## Constitution Check

- I and II. Neutral assembly only, authorized by the
  [ratified change](../../openspec/changes/split-factory-components/proposal.md).
- III and IV. Index the feature in the README. Keep contract source and
  review records distinct. Do not commit host paths or domain artifacts.
- V and VI. Require regression tests, strict OpenSpec, digest checks,
  immutable pin review and versioning assessment. These consumption pins
  are internal. No other repository is to read them as published contracts.
- VII. Deny inconsistent graph state. No new authority or runtime behavior.

## Project structure

Keep pins in `contracts/`, mounts in `components/`, the parent checker in
`scripts/`, regression fixtures in `tests/component_assembly/`, and
the public CI job in `.github/workflows/`. Review each step against
[the quickstart](quickstart.md).

## Complexity tracking

No constitution exception requested. No product-specific runtime dependency.
