## Context

The first two members of the clearing register were admitted by a reviewed
spec delta before any consumer could dispatch them. The station preflight
needs its own entry and output type: the existing readiness probe reports a
different set of facts, and its runner groups are not QA worker pools.

## Goals / Non-Goals

- Permit one bounded, noninteractive, read-only station check.
- Keep the private device, service-account, fixture, and repository bindings
  in consumer enrollment; the shared contract contains no private identity.
- No offline test operation, shell argument, package or host mutation,
  admission through a second workflow, or verdict on release qualification.

## Decisions

1. Operation ID `station-preflight`, worker profile
   `openbenches-shadow-qa`, lane `qa-preflight`. Proposed stable routing
   aliases are group `openbenches-shadow-qa`, label
   `host-qa-station-pilot`, runner `xfactory-station-preflight-cpc`.
   The label uses the worker's `host-<registration-id>` format for
   registration ID `qa-station-pilot`. The private consumer must resolve
   these to exactly one enrolled station, not reuse or widen a development
   runner group.
2. The host job has `checks_out_code: false`, `writes: false` outside
   runner temporary plumbing, `may_reference_secrets: false`,
   `token_scopes: []`, and a five-minute deadline. A short-lived hosted
   credential verifies the live hold independently; it never reaches the
   station. The controller and worker bytes are staged in the station's
   read-only managed binding, not downloaded by the runner.
3. Require a verified one-use sanction for the exact operation, station,
   correlation and source pin before queueing the station job. The
   hosted finalizer validates successful origin, receipt shape, exact
   source and controller pins, and `stationProfileSha256` against the
   independently enrolled digest; it uses `receipt.json`, the same basename declared by the
   worker profile. Report evidence separately from the ordinary readiness
   report. The station receipt does not claim that it checked the live hold.
4. The neutral output schema is
   `contracts/clearing/station-preflight-receipt.schema.yaml`, handling
   `internal-governance`, repository-affecting output false. It must
   exclude arbitrary output, personal identifiers, host paths and verdicts.

## Risks / Trade-offs

- A routed job, online runner, copied JSON, or green gate without a valid
  origin-correlated receipt does not qualify preflight.
- If the private approval or read credential is unavailable, or the hold
  changes, fail before allocating a runner. There is no manual-trigger bypass.
- Closing the gap is a separate contract realization and consumer pin
  change. Do not emulate admission by editing a vendor copy or widening an
  existing operation.

## Migration Plan

Review and ratify the exact spec. Realize the canonical member, its schema
and the closure checks under normal contract versioning. Only then advance
the consumer gitlink and vendor bytes together. Land the disabled hosted
and local worker path, verify a separate enrollment, and run one sanctioned
preflight. Withdrawal disables only this lane; nothing releases or moves an
existing runner or enables an offline action.

## Open Questions

Before realization, confirm the owning contract release, private sanction
issuer and dedicated runner registration identities. None is granted by
this draft.
