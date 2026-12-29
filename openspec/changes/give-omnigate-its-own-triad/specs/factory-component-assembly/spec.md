## MODIFIED Requirements

### Requirement: Component roots form a directed dependency tree

The reference stack SHALL consume xMind, xMesh and xMuscle through their
public assembly roots. xMuscle SHALL consume the Foundry through its public
assembly root as a neutral product dependency. The Foundry SHALL consume omniGate
through its public assembly root as a product dependency. Each root SHALL declare exactly
one assembly, one spec leg and one code leg. Validation SHALL reject missing
required edges for the declared stage, duplicate ownership of an edge,
cross-links between siblings, direct consumption of a foreign leg, and cycles.

**Modified over `split-factory-components`'s addition by give-omnigate-its-own-triad (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds omniGate as a component that only the Foundry selects.

#### Scenario: A developer checks out the complete factory
- **WHEN** the developer checks out the completed stack recursively at a recorded revision
- **THEN** each component resolves to the selected assembly and its two pinned legs
- **AND** the only route to the Foundry in this graph passes through xMuscle
- **AND** the only route to omniGate passes through the Foundry

#### Scenario: A second Foundry selection appears
- **WHEN** a change adds a direct Foundry pin to the reference stack or makes the Foundry depend on its parent assembly
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A second omniGate selection appears
- **WHEN** a change makes the reference stack or xMuscle select omniGate directly, or makes omniGate depend on the Foundry
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A parent has not been updated yet
- **WHEN** a parent selects a Foundry revision that contains omniGate before the parent's own check accepts it
- **THEN** the parent refuses the new selection and keeps its last accepted one

## ADDED Requirements

### Requirement: omniGate meets the rest of the Foundry at a versioned interface

omniGate SHALL be the only component that reads or writes its own records. Every other
component SHALL use an interface that omniGate or the shared contracts publish. Each
omniGate release SHALL carry a version number and a list of changes, and SHALL state any
change that an existing user must react to. The Foundry SHALL test omniGate together with
the launcher and the machine-side version that it selects. A parent SHALL record the exact commit
and digest and SHALL NOT rely on the version number alone.

#### Scenario: Another component reads the records directly
- **WHEN** a component opens omniGate's database or imports code that omniGate does not publish as an interface
- **THEN** the combination fails its test and the Foundry does not select it

#### Scenario: A release changes the interface
- **WHEN** a new omniGate release no longer supports the selected launcher or machine side
- **THEN** its list of changes says so
- **AND** the Foundry keeps the previous version until it has a tested combination

#### Scenario: A version label is moved
- **WHEN** a version number points to a different commit than the one a parent recorded
- **THEN** the parent keeps using its recorded commit and digest

### Requirement: Every factory uses the same omniGate code

Domain factories SHALL use released omniGate code without changing it. A factory SHALL
express its own needs through settings. Those settings SHALL NOT weaken a shared rule. When
settings cannot express a need, the need SHALL become a proposed change to omniGate. Each
factory SHALL choose when to select a new version. Factory settings, membership records,
machine details and keys SHALL stay out of omniGate's public repositories.

#### Scenario: One factory stays on an earlier version
- **WHEN** one factory selects a new omniGate release and another keeps its tested version, each with its own running copy
- **THEN** both continue to work with their own selection

#### Scenario: A factory needs different behavior
- **WHEN** a factory needs behavior that its settings cannot express
- **THEN** the change is proposed for omniGate itself
- **AND** the factory does not run its own altered copy

#### Scenario: A factory setting would allow more
- **WHEN** a factory's setting would allow work that a shared rule refuses
- **THEN** omniGate refuses the work
