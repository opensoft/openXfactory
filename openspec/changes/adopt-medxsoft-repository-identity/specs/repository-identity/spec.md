# repository-identity Delta: Adopt MedxSoft repository identity

## ADDED Requirements

### Requirement: Canonical repository identity
Live normative surfaces SHALL use a governed repository's current canonical
`<owner>/<repo>` identity. A redirect MUST NOT count as identity. Live
surfaces include all those read or validated as current, including
contracts, fixtures, examples, fixture-pinning tests and governance documents
with `Status:` `draft`, `staged`, `ratified`, `standard` or `record` in force.
A new owner changes identity even with unchanged history.
A redirect lapses when the former owner reuses the name.

#### Scenario: A governed repository is transferred to another organization
- **WHEN** a governed repository moves to a different owning organization
- **THEN** every live normative surface naming it MUST be updated to the new canonical `<owner>/<repo>` before the transfer is treated as governed
- **AND** the update MUST NOT be deferred on the grounds that the provider redirect still resolves

#### Scenario: Only the owner segment moved
- **WHEN** a transfer changes the owner segment and leaves the repository name unchanged
- **THEN** surfaces that name the repository WITHOUT an owner remain correct and MUST NOT be edited
- **AND** recorded commits, paths, and blob digests remain valid, the repository content being unchanged by the transfer

### Requirement: Published repository transfer mapping
openxFactory SHALL publish every governed transfer in machine-readable
`contracts/policies/repository-identity.yaml` with former and current identities
and the transfer date. The file carries `schema_version` and `kind` and is
registered in `contracts/manifest.yaml` with a per-file digest and consumption
rule. Like `legacy_mapping` in `contracts/policies/layer-vocabulary.yaml`, it
resolves frozen names anywhere in the corpus by lookup.

#### Scenario: A reader encounters a former identity
- **WHEN** a tool or a reviewer encounters a repository identity that names a former owner
- **THEN** `contracts/policies/repository-identity.yaml` MUST resolve it to the current canonical identity without modifying the surface that carries it

#### Scenario: A transfer leaves no live surface to rename
- **WHEN** a transferred repository is named nowhere in openxFactory in owner-qualified form
- **THEN** the transfer MUST still be recorded in the mapping, the mapping being the resolver for identities carried by any repository rather than an index of this one's edits

### Requirement: Immutable and dated records keep their recorded identity
Archived change packets, dated decision records and point-in-time verification
tables MUST NOT be rewritten to reflect a repository transfer. Readers MUST
resolve their recorded identities through the published transfer mapping.
This preserves the existing scope of immutability. Changing a verification
table's repository would falsely attribute the check to an address that did
not exist when the check ran.

#### Scenario: An archived packet names a former identity
- **WHEN** an archived change packet or its `evidence/` records a repository under its former identity
- **THEN** the bytes MUST NOT change
- **AND** the mapping supplies the current identity to any reader who needs it

#### Scenario: A dated verification table names a former identity
- **WHEN** a dated table pins a repository together with a commit, a path, and a blob digest
- **THEN** the repository column MUST keep the identity recorded at the verification
- **AND** a later reader resolves it through the mapping rather than by trusting the table to be current

### Requirement: A transfer is an additive content change
A repository transfer SHALL be an additive content change. Only values move.
It MUST NOT change any schema, field name, identifier or digest-identity rule.
A proposal MUST NOT reserve a minor. If a digest inventory member changes,
re-cut the bundle in policy order, allocating the version at realization.
That cut satisfies `release-surface-integrity` by matching the declared bundle
to the release surface. Published bundles are never rewritten.

#### Scenario: A transfer edits a release-surface member
- **WHEN** the rename changes the bytes of a file listed in the declared bundle's digest inventory
- **THEN** the change MUST re-cut the bundle as an additive minor with the version allocated at realization
- **AND** it MUST NOT hand-edit an existing inventory so that the comparison passes

#### Scenario: A pinned consumer holds a pre-transfer bundle
- **WHEN** a consumer resolves a bundle published before the transfer
- **THEN** every pinned path, digest, and identifier resolves byte-identically, and the former identity it carries is interpreted through the mapping

#### Scenario: An ordered inventory holds the transferred repository
- **WHEN** a transferred repository appears in an inventory whose entries are ordered by canonical identity
- **THEN** the entry MUST be re-sorted in the same change that respells it
- **AND** every pinned copy of that ordering MUST be re-sorted in the same commit, so the inventory and the artifacts that pin it never disagree
