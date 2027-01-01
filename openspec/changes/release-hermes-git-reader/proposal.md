---
Status: draft
Kind: governance
code_surface: openxFactory (Hermes release validators and tests, release manifest, changelog and generated successor digest inventory)
target_release: deferred-allocation
---

# Proposal for a Hermes Git reader release

## Why

A malformed Git tree listing can make release verification report a path absent or accept an incomplete record. The existing reader and timeout comparison passes local tests, but the published v4.9 inventory correctly refuses the changed validator bytes.

## What Changes

- Require a successful, empty exact lookup for absence. Reject malformed listings before any object read and keep the existing distinction between release evidence and dependency failures.
- Pair this correction with the separately tested inventory lookup optimization only if it passes the same proofs on the final candidate. Keep the original time limits.
- Prepare one successor bundle with a new inventory under the existing versioning policy. Allocate its version after checking integration order, compatibility and tag availability. Preserve every historical release. Before archive, replace the deferred allocation with the observed literal release and cite its landing surface.
- Require independent review on the exact candidate, all supported-domain regressions, explicit publication authority and verified annotated tag readback. This draft grants none of them.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-contract-ownership` gains a specific requirement for exact Git tree answers and fresh verification after a prior lookup.

## Impact

The proposed runtime changes affect `scripts/hermes_runtime_validation/content.py`, `scripts/hermes_runtime_validation/release.py` and their regression tests. A future cut also changes the manifest, changelog and newly generated inventory. No data schema, deployment, domain pin, codeXfactory publication, avatar rollout, release-list rollout or OpenSpec governance upgrade is included.
