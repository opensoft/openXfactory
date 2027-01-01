# Shared contract ownership

## ADDED Requirements

### Requirement: Exact tree listings establish release presence and absence

Release verification SHALL report absence only when a successful exact-path Git tree lookup returns no bytes. For a hit it SHALL require one complete NUL-terminated entry with valid metadata, the exact requested path and an eligible regular blob. Malformed, ambiguous or failed reads SHALL remain failures. A prior successful lookup SHALL NOT substitute for evidence of a later answer.

#### Scenario: An exact path is absent
- **WHEN** an available commit is queried successfully for a literal path and returns no bytes
- **THEN** the presence check reports absence and no blob identity is returned

#### Scenario: One valid entry matches
- **WHEN** the lookup returns one valid record for the exact path
- **THEN** verification uses the identified blob and checks its mode and content under the existing release rules

#### Scenario: Malformed answers after a successful lookup
- **WHEN** a subsequent lookup for a previously readable path returns a truncated entry, an empty record, an extra record or an entry without a metadata separator
- **THEN** the presence and identity checks refuse with an unavailable dependency
- **AND** no blob read follows the malformed answer and no prior value is substituted

#### Scenario: Unavailable objects remain unverified
- **WHEN** the store loses an object or the request times out after an earlier successful read
- **THEN** verification fails under the existing limits without recording equality, absence or release drift from that failed observation
- **AND** the separate inventory-path finding retains its existing meaning
