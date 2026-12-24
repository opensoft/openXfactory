---
Status: approved for development and testing
Authored: 2026-12-24
Kind: governance
code_surface: openxFactory
target_release: implemented (offline successor profile and conformance tests only)
---

# Bind logical ring workers to a single installation lease

## Why

The [v1 exchange](../../../contracts/worker-enrollment/README.md) grants
specific runner roles to fleet hosts and volunteer engineers. A contributor
who verifies a personal account needs neither of those roles. One PC may
serve two clinics with the same display name. A runner label cannot establish
which clinic authorized a particular worker.

## What Changes

- Require a distinct version and fresh proof for a verified person or a
  managed device. Reject v1 upgrades, generic registration and mixed versions.
- Issue one revocable installation lease with a bounded list of logical
  workers. Each identifies exactly one ring, execution profile and generation.
- Keep every reply outside live negotiation until a separate release decision.

## Capabilities

### New Capabilities

- `ring-enrollment-binding` governs offline negotiation and lease lifecycle.

### Modified Capabilities

None. Both existing v1 examples retain their original bytes and meaning.

## Impact

Brett Heap approved the successor design for development and testing on
2026-12-24 UTC in the OmniGate Connect working session.

> i approve T001 and T005 for development and testing.

The [assembly feature](https://github.com/opensoft/xFactory/tree/be2cf10426f053c0ace9325cbfb25cbf952adc5f/specs/005-omnigate-connect)
owns T005 and the broker consumes the candidate in T007. This is the
separate decision required by the [Rings design](../add-omnigate-rings/design.md).
Publication, rollouts, credentials, live leases and admission remain out of
scope. No changes to the published manifest or runner API.
