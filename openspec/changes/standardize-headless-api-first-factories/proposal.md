---
Status: ratified
Ratified: 2026-12-21 by Brett Heap at 990ef6ef9 (review/ratification.md)
Authored: 2026-12-20
Kind: governance
code_surface: openxFactory
target_release: implemented
---

# Standardize headless, API-first operation across DomainXfactories

## Why

A factory must keep working when its last UI goes offline. A replacement console must be able
to discover allowed actions, submit an authorized request and retrieve its outcome after a
disconnect. Today those guarantees depend on the individual domain and the client it happens
to ship.

[DTN-027](../../../docs/domain-neutralization-candidate-register.md#dtn-027-headless-api-first-domainxfactories)
proposes a split. The codeXfactory rehearsal passed its local gates. Ten independent review
findings still block its release. opsXfactory provides an independent Python implementation to
test portability. medXfactory tests whether the same model can preserve stricter subject
authority. These are migration candidates. Each domain still owns its adoption decision.
Brett Heap ratified only the additive opt-in profile and the three pilot plans. Required
enforcement is a separate later decision.

The [ratification record](review/ratification.md) identifies the approved revision, scope
and exclusions. The [decision request](review/decision-request.md) preserves the prior review.

## What Changes

Adopt **Option B**, a common architecture with reusable, versioned components. Each domain
operates independently and owns its applications, data and decisions.

- Require a versioned machine-readable API for factory access by UIs, automation and tool
  clients. Use the same application services and authorization for equivalent actions. Keep
  human decisions bound to the authorized human and available through any conforming client
  that presents human-bound authentication.
- Separate durable admission, worker ownership, scheduling and evidence from UI processes.
  Preserve independent progress, recoverable operation identities and verifiable results
  across disconnection, takeover and restore. Keep uncertain effects suspended until resolved.
- Deliver versioned decision tables for operation tracking and worker recovery, Node and
  Python interpreters that share only those tables, a contract validator and a pinned
  conformance suite that acts as an independent client. Client SDK generation is deferred.
  Allow alternative implementations that pass the same behavior tests.
- Require independent release and reversal of supported clients, APIs and workers. Keep
  compatibility adapters until every affected caller is accounted for and restoration has been
  demonstrated.
- Introduce the profile as an additive opt-in profile that lands on main outside the contract
  bundle and stays provisional until the three pilots report. Pilots verify a separate profile
  pin alongside their released contract. After all three reports, an additive minor release
  requires its own compatibility, digest and tag evidence. A later, separately ratified
  decision may make it the default for new factories and a required target for existing
  factories through governed upgrades. Old pins continue to describe their original
  obligations.

## Capabilities

### New Capabilities

- [`factory-api-first`](specs/factory-api-first/spec.md) defines the API, application service and authority boundaries.
- [`factory-headless-execution`](specs/factory-headless-execution/spec.md) defines durable work, recovery and verifiable outcomes.
- [`factory-client-independence`](specs/factory-client-independence/spec.md) defines client isolation, release compatibility and adapter retirement.
- [`factory-runtime-components`](specs/factory-runtime-components/spec.md) defines the reusable components, portability tests and ownership model.

### Modified Capabilities

- [`domain-conformance-checks`](specs/domain-conformance-checks/spec.md) adds a pinned headless profile check as a conditional member of the conformance pack, with a staged adoption rule.

## Impact

openXfactory owns the specifications, contract release, decision tables and interpreters,
conformance driver and provider double, starter integration and verifier. One upstream
Speckit feature owns realization. The [design and eight-phase migration
plan](design.md#phased-migration-plan) assigns separate adoption work to codeXfactory,
opsXfactory and medXfactory. The [handoff](tasks.md) defines how upstream realization and
downstream acceptance are distinguished.

No domain code, provider permissions, production data, managed deployment, release pin,
contract version or legacy route changes with this proposal. The aggregation repository
continues to pin compatible releases. No shared database, mandatory language, central hosted
service or common UI is required.
