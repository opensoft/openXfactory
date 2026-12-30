## MODIFIED Requirements

### Requirement: A neutral product may vendor one openxFactory contract, and names the version it pins
A neutral product repository MAY keep a DIGEST-PINNED copy of ONE `openxFactory` contract that its own validator reads, and MUST identify the `openxFactory` contract version it pins —
mirroring
`openspec/specs/shared-contract-ownership/spec.md:27`, whose text is scoped to
INSTALL repositories ("an install repo needs a runtime adapter, generated client,
smoke fixture, or pinned schema copy") and therefore does not license this
reverse vendoring on its own. The vendored copy SHALL be registered in the
product's own `contracts/manifest.yaml` as a CONSUMED member and never as an
owned one — `compatibility: canonical_openxfactory_contract`, an `adapter_owner`
naming `openxFactory`, and a digest EQUAL to the pinned `openxFactory` row's — so
that `shared-contract-ownership:142`'s all-markers-together publisher test is met
in the product repository without it claiming ownership of an `openxFactory`
contract; and a CONSUMED member SHALL be excluded from the product's own release
surface and from that release's digests file.

**Modified by `move-contracts-to-components`:** the text above is unchanged, and this
paragraph is added. The limit of one contract SHALL NOT apply to a component
that owns a contract family under `factory-component-assembly`. That component MAY keep one
digest-pinned copy of EACH shared `openxFactory` contract, and of each shared checker module, that
its families read. It MAY instead use a shared module as a published package at an exact version.
`openxFactory` SHALL first register each such file in its manifest with a digest. The component
SHALL list every copy with the family that needs it, SHALL take all copies from one `openxFactory`
release, and SHALL meet every other condition of this requirement for each copy.

#### Scenario: A product's validator reads an openxFactory schema
- **WHEN** a neutral product's validator needs an `openxFactory` schema to enforce its own vocabulary
- **THEN** the product keeps that schema as a digest-pinned vendored copy AND names the `openxFactory` contract version it pins

#### Scenario: A vendored copy is registered as owned
- **WHEN** a vendored foreign contract is registered as an OWNED manifest member of the product
- **THEN** the registration is false and refused, because the product publishes no `openxFactory` contract

#### Scenario: The product cuts a release bundle
- **WHEN** the product cuts a release and enumerates its release surface
- **THEN** a consumed member is excluded from that surface and from the release's `digests.yaml`, so the product never claims to release bytes it does not own

#### Scenario: A component needs more than one shared file
- **WHEN** a component owns a family whose checker reads a shared contract and imports a shared checker module
- **THEN** it keeps both as digest-pinned copies from the same release, each listed with the family that needs it

#### Scenario: A copy is not registered or not needed
- **WHEN** a component keeps a copy that `openxFactory` has not registered, or that none of its families reads
- **THEN** its own check refuses the copy
