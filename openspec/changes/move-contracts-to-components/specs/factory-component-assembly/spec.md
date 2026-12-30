## MODIFIED Requirements

### Requirement: Public components preserve contract and operational authority

The reference stack SHALL retain ownership of domain-neutral interfaces,
compatibility policy and versioned releases. Components SHALL consume shared
interfaces by immutable release identity with verified contents. The public
build SHALL use only approved public inputs and synthetic fixtures. It SHALL
exclude operational data, private history, domain-specific decisions, machine
credentials, provider bindings and install procedures.

**Modified over `split-factory-components`'s addition by move-contracts-to-components (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds one exception. A component SHALL own each contract family that has moved to it under this specification. The reference stack SHALL keep ownership of every other domain-neutral interface, of the compatibility policy and of the versioned release that consumers pin.

#### Scenario: No private access is available
- **WHEN** an independent contributor tests a component using only its public inputs
- **THEN** its offline conformance checks run without a private token or a live worker

#### Scenario: A domain checks compatibility
- **WHEN** a domain checks an incoming component revision
- **THEN** the domain retains its current contract selection and compares the candidate separately
- **AND** no domain content is published or authority delegated as a side effect

#### Scenario: A component owns a moved family
- **WHEN** a contract family has moved to a component
- **THEN** the component publishes that family and the reference stack selects an exact version of it
- **AND** the component gains no right to approve, dispatch, operate a service or change a domain's pin

## ADDED Requirements

### Requirement: A contract family moves to one component as a whole

Each contract family below SHALL have one home. A family stays in openXfactory until the owner has
approved its move and the move has landed.

- **openXmind:** review councils, intent compliance, the Hermes runtime and overlay contracts, and
  the learning records. The learning records are the crystallizer, capability steward, pattern
  ledger and derived model families.
- **openXmesh:** the memory gateway and the avatar families.
- **openXmuscle:** the Omnigent contracts.
- **omniGate:** the ring rules, under its own ratified change.

A move SHALL carry the family's contracts, examples, canonical specs, checker and tests together.
It SHALL record the source commit and digest of every file, and SHALL NOT change a schema's
identifier. Contracts, examples and specs SHALL go to the component's spec leg. Checkers, tests and
reference code SHALL go to its code leg. Change history SHALL stay in openXfactory. A family SHALL
NOT move while another open change edits its specs.

Shared contracts, workflow and merge policy, role definitions and release tools SHALL stay in
openXfactory. So SHALL any test that covers several components at once. A component SHALL NOT read
a sibling's contracts and SHALL NOT mount openXfactory.

#### Scenario: One family moves
- **WHEN** the owner approves the move of one family and it lands
- **THEN** its contracts, examples, specs, checker and tests are edited only in the owning component
- **AND** every family that has not moved stays where it was

#### Scenario: Part of a family is left behind
- **WHEN** a move leaves a spec, example or checker of the family editable in openXfactory
- **THEN** the check refuses the move and names the file

#### Scenario: A family needs a sibling's contract
- **WHEN** a contract or checker in one component reads a contract that a sibling component owns
- **THEN** the component's check refuses it until the common part is a shared contract in openXfactory

### Requirement: openXfactory publishes one tested set

Each openXfactory contract release SHALL list the exact commit of every component it selects, and
the path and digest of every contract file that release offers. openXfactory SHALL publish a release
only after it has tested those versions together. A domain factory SHALL need only that one release
to find and check every shared contract. It SHALL NOT have to choose component versions itself.

#### Scenario: A factory checks its contracts
- **WHEN** a domain factory checks out its pinned openXfactory release with the listed components
- **THEN** it can verify every contract file against that release alone

#### Scenario: A component publishes a newer contract
- **WHEN** a component releases a new contract version that openXfactory has not selected
- **THEN** no domain factory receives it and every existing pin stays valid

#### Scenario: The versions were not tested together
- **WHEN** a release lists a component version that was not part of its test run
- **THEN** openXfactory refuses to publish the release

### Requirement: A moved contract is judged from outside

For each family that has moved, openXfactory SHALL keep a minimum list of the cases that the family
must pass. Each entry SHALL have the digest of its input and its expected result. openXfactory SHALL
select a component version only when it passes the newest list.

The owner SHALL approve any change that removes a case, accepts an input that was refused before, or
breaks an existing user. A pull request that selects a new component version SHALL be judged by the
checker that was selected before it.

#### Scenario: A component loosens its own rule
- **WHEN** a component release accepts an input that the minimum list says must be refused
- **THEN** openXfactory refuses to select that release

#### Scenario: A change would judge itself
- **WHEN** a pull request selects a new version of the component whose checker guards that pull request
- **THEN** the previously selected checker decides the result

#### Scenario: A case is removed
- **WHEN** someone removes a case from the minimum list without the owner's approval
- **THEN** the change is refused

### Requirement: Old locations work until one breaking release

When a family moves, openXfactory SHALL keep an identical copy of each contract and example at its
old path, marked in the manifest as relocating. Old checker commands SHALL keep working and SHALL
run the component's checker. The copies SHALL NOT be edited, and a check SHALL compare them with the
selected component version on every change.

All old locations SHALL be removed together in one breaking release, `contract-v5.0`. That release
SHALL come only after every moved family has been published at both locations in at least one full
minor release. The changelog SHALL list each old path with its new one.

#### Scenario: A factory has not upgraded
- **WHEN** a domain factory stays on its current release while families move
- **THEN** its paths, commands and digests keep working unchanged

#### Scenario: Someone edits an old copy
- **WHEN** a copy at an old path differs from the selected component version
- **THEN** the check fails and names the file to edit in the component

#### Scenario: A removal comes too early
- **WHEN** the breaking release would remove a family that has not had a full minor release at both locations
- **THEN** openXfactory refuses to publish it
