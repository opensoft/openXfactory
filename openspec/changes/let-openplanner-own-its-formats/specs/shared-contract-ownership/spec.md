## MODIFIED Requirements

### Requirement: Canonical contract home
`openxFactory` SHALL define the canonical home for shared factory contracts that
govern behavior between factory subsystems or across DomainxFactories. Migrated
contracts SHALL preserve source provenance and consumer compatibility
expectations. Domain-specific artifact schemas and workflow gate contracts MAY
live in the owning DomainxFactory when they preserve upstream `openxFactory`
references.

**Modified by `move-contracts-to-components`:** the text above is unchanged, and this
paragraph is added. A shared contract family that has moved under
`factory-component-assembly` SHALL have its canonical home in the owning component, and
`openxFactory` SHALL reference it through the component version it selects. A new shared contract
SHALL start in `openxFactory` unless its family has already moved. A new contract in a moved family
is part of that family, and every rule for the family SHALL apply to it before it is selected.
Wherever a canonical requirement names openxFactory as the owner or home of the contracts of a family
that has moved, it SHALL mean the owning component.

**Modified by `let-openplanner-own-its-formats`:** the text above is unchanged, and this
paragraph is added. openPlanner is a standalone neutral product and not a part of the factory. Its
own formats, as `factory-component-assembly` defines them, SHALL have their home in openPlanner from
the start. The rule that a new shared contract starts in `openxFactory` SHALL NOT apply to them, and
they SHALL NOT count as a moved family. When the factory uses them between its parts, openXfactory's
registered selection SHALL count as the reference from `openxFactory/contracts/`.

#### Scenario: Shared schema is introduced
- **WHEN** a schema or contract governs behavior between two or more factory subsystems or DomainxFactories
- **THEN** the canonical contract MUST be defined or referenced from `openxFactory/contracts/`

#### Scenario: Domain artifact schema is introduced
- **WHEN** a schema defines a domain-specific artifact such as a software PR admission packet, clinical review package, operations runbook result, ledger close packet, or campaign workflow artifact
- **THEN** the canonical implementation schema MUST live in the owning DomainxFactory
- **AND** the artifact MUST retain required upstream `openxFactory` scope, gate, and traceability references

#### Scenario: Subsystem adapter needs a contract
- **WHEN** an install repo needs a runtime adapter, generated client, smoke fixture, or pinned schema copy
- **THEN** the install repo MAY keep an implementation copy but MUST identify the corresponding `openxFactory` contract version or owning DomainxFactory contract version

#### Scenario: Existing schema is migrated
- **WHEN** a shared schema is copied from an install repo into `openxFactory/contracts/`
- **THEN** the canonical copy MUST identify the source path, intended consumers, compatibility reference, and adapter ownership rule

#### Scenario: A family has moved to a component
- **WHEN** someone changes a contract in a family that has moved
- **THEN** the change MUST be made in the owning component
- **AND** `openxFactory` MUST reference it through the selected component version

#### Scenario: A component starts a new contract on its own
- **WHEN** a component publishes a new shared contract whose family has not moved
- **THEN** `openxFactory` refuses to select it, and the contract MUST start in `openxFactory/contracts/`
- **AND** this does not apply to openPlanner's own formats

#### Scenario: openPlanner adds a field to its plan format
- **WHEN** openPlanner publishes a new version of its plan format with a new field
- **THEN** it needs no change in `openxFactory/contracts/`
- **AND** the factory keeps the version that it selected until it selects the new one
