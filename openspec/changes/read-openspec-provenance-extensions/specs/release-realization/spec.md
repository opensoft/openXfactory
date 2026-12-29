## ADDED Requirements

### Requirement: Read both provenance field spellings without altering evidence

The factory SHALL accept a single spelling per field in change metadata. It SHALL read `origin` and `x-origin` as one field, and `related` and `x-related` as another. It SHALL reject ambiguous or duplicate declarations and preserve original text for archive retention. These aliases SHALL NOT apply to support manifests.

#### Scenario: Existing metadata stays readable
- **WHEN** an active or archived packet uses the original keys
- **THEN** origin checks, references and former identities remain available without rewriting any record

#### Scenario: Extension fields preserve checks
- **WHEN** a packet uses either or both extension names
- **THEN** proposal verification and document health evaluate the same values, including links and custom fields
- **AND** a writer refuses to overwrite an existing origin

#### Scenario: Mixed aliases cannot hide a value
- **WHEN** two spellings of the same field occur or a mapping repeats a key
- **THEN** the gate rejects the ambiguous packet even if the values agree

#### Scenario: A rename after ratification is a mutation
- **WHEN** the archived declaration differs from the ratified origin by key spelling alone
- **THEN** retention rejects the change unless the established disposition process authorizes it
