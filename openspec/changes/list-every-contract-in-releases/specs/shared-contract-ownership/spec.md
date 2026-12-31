## MODIFIED Requirements

### Requirement: Contract version pinning
Install repositories SHALL pin compatible contract bundles from `openxFactory`
before runtime adapters are treated as compatible. A governed bundle pin SHALL
include the canonical repository, published bundle tag, exact repository commit,
canonical manifest path/digest, release-inventory path/digest, and unique required
contract entries containing contract ID, repository-relative path, schema version,
and SHA-256 digest. Its own compatibility-manifest digest SHALL be bound from an
external runtime manifest or realization record rather than self-recorded. Online
Gate verification SHALL prove the annotated tag on the canonical remote; offline
runtime verification SHALL resolve exact commit/tree/blob objects already present
locally. Both modes SHALL fail closed for branch refs, tag-only refs, duplicate IDs
or paths, missing bundle members, path traversal, symlink escape, version mismatch,
or digest drift. For this Gate G0 handoff, the consumer receipt SHALL require
`opensoft/xFactory-Hermes-Install` and SHALL reject `FarHeap/Hermes-Install`
before resolving downstream objects.

**Modified by `list-every-contract-in-releases`:** the text above is unchanged, and this
paragraph is added. When the
release inventory says that a component holds a required file, the consumer SHALL use the path, the
repository and the commit that the inventory gives, and SHALL check the digest there. It SHALL NOT
choose or pin a version of that component itself. While the inventory gives an old path as another
name, the consumer MAY check the copy at that path in openXfactory instead, and then needs no component
checkout. Both modes SHALL fail closed when a commit that they need is not available, and SHALL name the
repository.

#### Scenario: Install repo consumes a contract
- **WHEN** `Hermes-Install`, `Omnigent-Install`, `Keycloak-Install`, `OpenXPKI-Install`, `OmniWorker-Install`, or `OpsxFactory-Gateway-Install` consumes a shared contract
- **THEN** it MUST document and verify the exact published `openxFactory` bundle tag and commit
- **AND** it MUST pin the required contract paths, schema versions, and per-file digests

#### Scenario: Published tag is verified
- **WHEN** an install repository verifies a bundle pin
- **THEN** the tag MUST be annotated, published remotely, and dereference to the exact pinned commit
- **AND** the canonical manifest and changelog MUST declare the same bundle version

#### Scenario: Pinned file drifts
- **WHEN** bytes read from a pinned contract path at the exact commit do not match the recorded digest
- **THEN** compatibility validation MUST fail before runtime realization

#### Scenario: Runtime verifies without a network connection
- **WHEN** the exact pinned commit, trees, blobs, manifest, and release inventory are already present locally
- **THEN** offline verification MUST reproduce every required digest without consulting a mutable working tree

#### Scenario: Compatibility manifest is modified
- **WHEN** the compatibility manifest bytes do not match the digest bound by runtime or realization evidence
- **THEN** compatibility validation MUST fail

#### Scenario: Contract changes incompatibly
- **WHEN** a shared contract change would break an install repo adapter or smoke test
- **THEN** the change MUST be split from adapter migration or explicitly approved as a breaking change

#### Scenario: Existing consumer retains an older pin
- **WHEN** a consumer remains on an older valid bundle pin during an additive release
- **THEN** that consumer remains conformant to its pinned contract until it deliberately upgrades

**Removed from canon by refresh-install-repository-enumerations-opsxfactory-gateway (2026-10-08):** ``**WHEN** `Hermes-Install`, `Omnigent-Install`, `Keycloak-Install`, `OpenXPKI-Install`, or `OmniWorker-Install` consumes a shared contract`` — the bullet is REPLACED rather than deleted, by the widened trigger above it. The edit is a list extension and nothing else: `OpsxFactory-Gateway-Install` is appended in canon's own order and canon's own spelling, and canon's own `or` moves to stand before the last name, as it did when the fifth name was added, so the serial comma is preserved and every other word is canon's. Every other clause of this requirement is canon's words, the Gate G0 handoff sentence included: that sentence requires one remote for one consumer receipt and is not an index of install repositories, so it is carried unchanged and not widened.

#### Scenario: A required contract is held by a component
- **WHEN** an install repository requires a contract that its pinned release lists at a component commit
- **THEN** it MUST verify the file's digest at that commit
- **AND** its bundle pin MUST need no separate component version

#### Scenario: A consumer still uses the old path
- **WHEN** the pinned release gives a contract's old path as another name
- **THEN** the consumer can verify the copy at the old path without a component checkout

#### Scenario: The component is missing offline
- **WHEN** offline verification needs a component commit that is not present locally
- **THEN** verification MUST fail closed and name that repository
