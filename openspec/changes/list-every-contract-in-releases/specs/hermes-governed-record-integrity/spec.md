## MODIFIED Requirements

### Requirement: Published bundle identity is reproducible
The v2 family SHALL be published only as part of an additive contract bundle whose manifest, changelog, annotated tag, exact repository commit, contract IDs/paths/schema versions, and canonical release digest inventory agree. The inventory SHALL live at `contracts/releases/<bundle-tag>.digests.yaml`, validate against `contracts/releases/release-digest-inventory.schema.yaml`, list repository-relative regular-file paths in bytewise order, and encode raw Git blob hashes as lowercase `sha256:<64hex>`. It SHALL include every required Hermes runtime schema, SQL file, migration, validator, fixture/index, modified static schema/validator, manifest, changelog, and contract README while excluding the inventory itself. The release verifier SHALL validate candidate bytes before commit and derive exact bytes from the pinned Git commit after commit/tag.

**Modified by `list-every-contract-in-releases`:** the text above is unchanged, and this
paragraph is added. From
the first release cut under "A release lists every contract file it offers" in
`release-surface-integrity`, that requirement SHALL decide which files the inventory lists. The
inventory MAY then list a file that a component holds. Its path is the path in a complete openxFactory
checkout. Its exact bytes SHALL come from the component's Git objects at the commit that the release
commit selects through its pins and submodule entries. A component's branch or working tree SHALL NOT
be used. The inventory SHALL still not record openxFactory's own release commit.

#### Scenario: Release candidate is realized
- **WHEN** the next available bundle version is allocated after final rebase
- **THEN** contract files, manifest, changelog, and digest inventory MUST be committed atomically
- **AND** the complete suites and independent review MUST pass against that exact candidate commit before tagging
- **AND** the exact reviewed commit MUST be reachable from published `origin/main`
- **AND** a merge-created replacement commit MUST rerun all gates and review before the matching annotated tag points to it

#### Scenario: Tag is missing or movable evidence is used
- **WHEN** the bundle tag is absent remotely or a consumer relies on a branch, tag, or working-tree file without the exact commit and digest
- **THEN** publication or consumption MUST fail closed

#### Scenario: Manifest contains a host-local path
- **WHEN** release metadata contains a host-absolute source or contract path
- **THEN** release validation MUST fail

#### Scenario: Digest inventory membership is incomplete
- **WHEN** a required semantic file is absent, duplicated, out of order, symlinked, or hashed after text canonicalization rather than from raw Git blob bytes
- **THEN** release validation MUST fail

#### Scenario: Legacy local source path is removed
- **WHEN** `source_compatibility_ref.local_source_path` is removed from the manifest in the additive bundle
- **THEN** a repository-wide consumer audit MUST prove no supported consumer requires it
- **AND** canonical source repository and commit provenance MUST remain

#### Scenario: A component file is changed only in a working tree
- **WHEN** the working tree of a component differs from the commit that the release commit selects
- **THEN** the inventory MUST be built and checked from the selected commit's Git objects, and the working tree MUST NOT change the result

#### Scenario: A component file is recorded from an unselected commit
- **WHEN** the inventory gives a component commit that the release commit does not select
- **THEN** release validation MUST fail
