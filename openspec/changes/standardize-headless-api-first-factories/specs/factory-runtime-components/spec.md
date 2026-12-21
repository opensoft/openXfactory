## Purpose

Make the neutral architecture reusable as released software and reproducible tests while
leaving deployments and domain authority independent.

## ADDED Requirements

### Requirement: Reusable and independently consumable components

openXfactory SHALL provide versioned offline reference components for contract validation,
operation tracking and worker recovery decisions. openXfactory SHALL publish versioned
decision tables for tracking and recovery and maintain independent Node and Python
interpreters. They share only the published tables as decision logic. Client generation is
outside this profile edition. Each component MUST declare inputs, outputs, supported contract
versions, source revision, immutable artifact identity and behavior vectors. Each MUST run
without a network listener, provider keys, a UI or a specific domain implementation. An
installer SHALL verify the artifact and compatibility range before use.

A release record SHALL identify withdrawals by digest. A domain gate MUST reject any active,
candidate or rollback selection containing a withdrawn digest. Only independently verified
eligible alternatives MAY remain selectable.

#### Scenario: A domain consumes only the operation tracker

- **WHEN** a domain supplies a compatible operation handle, trusted observations and a retry policy
- **THEN** the component returns a bounded poll, retry, stop or reconcile decision without performing external I/O
- **AND** installation requires neither the other components nor another domain's stack

#### Scenario: A shared component changes behavior

- **WHEN** candidate output differs from an accepted vector or the digest differs from the release record
- **THEN** the verifier blocks substitution and an eligible previous compatible component remains selectable if available, otherwise the switch is blocked

#### Scenario: A component digest is withdrawn

- **WHEN** the release record marks a component digest withdrawn and a domain still pins it
- **THEN** the domain gate fails and names the withdrawn component
- **AND** an eligible previous compatible component remains selectable if available, otherwise the switch is blocked

### Requirement: Language-independent conformance and domain overlays

The neutral profile SHALL define semantic roles, extension boundaries and reproducible
synthetic conformance vectors without requiring a domain noun, provider, language, UI or
store. Before the provisional profile lands, the Node and Python interpreters MUST
independently pass the same vectors, including negative controls. Each changed profile digest
MUST repeat this check. Until the three pilots report, the profile SHALL be provisional: it
lands outside the contract bundle, adopters pin it by commit and file digest, and it MAY be
revised from pilot findings. Its registration in a contract bundle SHALL end provisional
status. Domains MAY supply equivalent implementations and stricter overlays. An overlay MUST
NOT weaken an authority, evidence, retry or recovery invariant.

Equivalence SHALL be shown on the pinned vectors and on fault schedules generated from a
per-run seed that the result records.

#### Scenario: Two implementations use different resource models

- **WHEN** different runtime bindings process the same neutral command, conflict, interruption and recovery fixtures
- **THEN** the conformance driver observes equivalent authorization outcomes, effect counts and evidence obligations
- **AND** a model with no engineering, operations or medical fields passes the neutral contract

#### Scenario: An overlay weakens a refusal

- **WHEN** an overlay turns a required human decision into a machine permission or accepts unverified completion
- **THEN** the verifier refuses that overlay even if the domain-specific schema is valid

#### Scenario: An implementation matches only the pinned vectors

- **WHEN** a candidate reproduces every pinned vector and diverges on a fault schedule generated from the run's seed
- **THEN** the verifier refuses the substitution and records the seed
