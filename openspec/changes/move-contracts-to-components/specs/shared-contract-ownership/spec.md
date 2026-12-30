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

### Requirement: Avatar-client contract ownership and consumer pinning
openxFactory SHALL own the canonical avatar-client contract kernel — the AVC
schemas, shared definitions, session-outcome, event, command, and
consent-purpose registries, fixtures, compatibility rules, and the
schema/fixture validator — under
`contracts/avatar-client/`, authored as YAML-serialized JSON Schema (draft
2020-12) and registered in `contracts/manifest.yaml` under the repository
contract changelog policy.

Each published bundle SHALL have one matching manifest version, changelog
entry, annotated tag, exact release commit, and per-file digests. Consumer
repositories SHALL own their language bindings and local adapters and SHALL
record the compatible bundle tag while pinning the exact openxFactory commit
and per-file digests. Bindings MAY be hand-written or generated; either way the consumer
SHALL prove conformance by executing the canonical valid, invalid,
compatibility, and redaction fixtures of the pinned contract release in its
CI. Provider DTOs, generated bindings, copied schemas, and client models
MUST NOT become canonical neutral semantics.

**Modified by `move-contracts-to-components`:** the text above is unchanged, and this
paragraph is added. It applies once the avatar family has moved under
`factory-component-assembly`. From then on, wherever this requirement or one of its scenarios names
openxFactory as owner, or `openxFactory/contracts/avatar-client/` as location, it SHALL mean the
owning component and its contract folder. Consumers SHALL keep pinning an exact openxFactory
release, which lists the component commit and the per-file digests.

#### Scenario: Avatar runtime contract is introduced
- **WHEN** a schema governs shared session requests, results, events, confirmations, retention, personas, commands, or snapshots
- **THEN** its canonical schema, registry entries, and conformance fixtures MUST live under `openxFactory/contracts/avatar-client/`

#### Scenario: Contract bundle release identifiers disagree
- **WHEN** the manifest version, changelog release, annotated tag, release commit, or registered file digests do not identify the same realized bundle
- **THEN** release validation MUST fail and consumers MUST NOT be instructed to upgrade

#### Scenario: Consumer records only a contract tag
- **WHEN** a consumer records a bundle tag without the exact compatible commit and required file digests
- **THEN** consumer conformance MUST fail because the tag alone is not a content-addressed pin

#### Scenario: Client models drift from the pinned contract
- **WHEN** a consumer's models fail the canonical fixture suite of its pinned contract release
- **THEN** the consumer's release validation MUST fail

#### Scenario: Provider event is added
- **WHEN** a provider adds or changes an event or field
- **THEN** it MUST remain in the owning provider adapter unless a reviewed cross-provider semantic requirement justifies a neutral contract evolution

#### Scenario: The avatar family has moved
- **WHEN** a consumer upgrades to a release published after the move
- **THEN** it MUST pin that openxFactory release and check the per-file digests listed for the component
- **AND** the canonical fixtures of the pinned release MUST still pass in its CI

### Requirement: Avatar runtime reference ownership
openxFactory SHALL own the deterministic broker/control reference modules,
the fail-closed authority stub, the contract validator, and the server-side
provider adapter shape needed to prove the neutral contracts, all as
non-deployable reference code under `xfactory/avatar_runtime/`. Production
deployment, hosting, and operations SHALL be defined by the
live-qualification successor change consistent with repo-boundary
governance. The client repository SHALL own only distributable client
concerns.

DomainxFactories SHALL specialize through the avatar-first UI profile (the
domain overlay carrier), a mapping from neutral avatar purpose IDs to the
owning consent authority, and optional stricter domain purpose IDs, each
pinned to a compatible contract release. The memory-gateway consent profile
MAY be adapted by a domain but SHALL NOT become the neutral media-consent
contract. A domain overlay MUST NOT copy or fork the broker protocol,
authority rules, or canonical event and command vocabulary.

**Modified by `move-contracts-to-components`:** the text above is unchanged, and this
paragraph is added. It applies once the avatar family has moved under
`factory-component-assembly`. From then on, wherever this requirement or one of its scenarios names
openxFactory or `xfactory/avatar_runtime/`, it SHALL mean the owning component and its code
repository. The reference runtime SHALL stay non-deployable there, and every limit in this
requirement SHALL apply unchanged.

#### Scenario: Server-side provider integration is implemented
- **WHEN** code creates provider calls, holds a provider key, attaches sideband control, or configures tools and prompts
- **THEN** that code MUST live in the openxFactory reference runtime or a separately approved server trust boundary and MUST NOT live in the distributable client

#### Scenario: Domain overlay adopts the runtime
- **WHEN** a DomainxFactory publishes persona, speech-gate, consent-purpose, retention, or handoff specialization
- **THEN** it MUST identify its immutable overlay version, consent-authority mapping, and compatible contract release without redefining neutral authority or transport semantics

#### Scenario: The reference runtime has moved
- **WHEN** the component holds the avatar reference runtime
- **THEN** it MUST contain no listener, provider credential or deployable application
- **AND** production avatar server code MUST NOT be added to it
