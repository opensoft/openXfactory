# Factory component assembly

## Purpose

Let a factory select a tested set of independently developed components and
reproduce it without following the latest branch or accessing a private domain.

## ADDED Requirements

### Requirement: Component roots form a directed dependency tree

The reference stack SHALL consume xMind, xMesh and xMuscle through their
public assembly roots. xMuscle SHALL consume the Foundry through its public
assembly root as a neutral product dependency. Each root SHALL declare exactly
one assembly, one spec leg and one code leg. Validation SHALL reject missing
required edges for the declared stage, duplicate ownership of an edge,
cross-links between siblings, direct consumption of a foreign leg, and cycles.

#### Scenario: A developer checks out the complete factory
- **WHEN** the developer checks out the completed stack recursively at a recorded revision
- **THEN** each component resolves to the selected assembly and its two pinned legs
- **AND** the only route to the Foundry in this graph passes through xMuscle

#### Scenario: A second Foundry selection appears
- **WHEN** a change adds a direct Foundry pin to the reference stack or makes the Foundry depend on its parent assembly
- **THEN** validation refuses the topology and identifies the offending edge

### Requirement: Consumption is explicit and reproducible

Each consuming assembly SHALL verify its own recorded gitlink, checkout,
source identity, immutable commit and tree digest, and all applicable file
digests and workflow references. It SHALL fail closed on disagreement, a
missing nested checkout, a mutable selector or a stale pin. A sibling checkout
SHALL NOT substitute for an absent mount. A pin change SHALL retain the
existing human review requirements.

#### Scenario: A component releases independently
- **WHEN** a new Foundry code commit lands before its assembly and consumers select it
- **THEN** a fresh checkout of the previous stack continues to select the previous code

#### Scenario: An inconsistent revision is proposed
- **WHEN** a gitlink, workflow reference or digest differs from the selected revision
- **THEN** the affected assembly refuses the update and identifies the mismatch

#### Scenario: The nested checkout is absent
- **WHEN** another Foundry clone exists beside the consumer but the declared mount is empty
- **THEN** validation fails with the missing mount and a checkout remedy

### Requirement: Public components preserve contract and operational authority

The reference stack SHALL retain ownership of domain-neutral interfaces,
compatibility policy and versioned releases. Components SHALL consume shared
interfaces by immutable release identity with verified contents. The public
build SHALL use only approved public inputs and synthetic fixtures. It SHALL
exclude operational data, private history, domain-specific decisions, machine
credentials, provider bindings and install procedures.

#### Scenario: No private access is available
- **WHEN** an independent contributor tests a component using only its public inputs
- **THEN** its offline conformance checks run without a private token or a live worker

#### Scenario: A domain checks compatibility
- **WHEN** a domain checks an incoming component revision
- **THEN** the domain retains its current contract selection and compares the candidate separately
- **AND** no domain content is published or authority delegated as a side effect

### Requirement: Promotion is reversible and separately authorized

A parent SHALL advance only after independent component tests, recursive
checkout, compatibility and restore checks pass. Release-sensitive paths SHALL
retain their existing behavior until an approved migration records the
replacement, deprecation and rollback. Advancing an assembly SHALL confer no
permission to operate a service or change a domain's pin.

#### Scenario: An upgrade fails qualification
- **WHEN** a candidate breaks compatibility or fails its restore test
- **THEN** the consuming assembly retains its last accepted revision and the component remains independently available

#### Scenario: A promoted file-only component is rolled back
- **WHEN** a consumer reverts its complete selection and checks out that revision recursively
- **THEN** the previous root, legs, workflows and evidence agree again without rewriting a published tag
