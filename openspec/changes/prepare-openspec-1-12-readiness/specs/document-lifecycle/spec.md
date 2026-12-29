# document-lifecycle

## ADDED Requirements

### Requirement: A promoted specification carries a written Purpose, repaired in the promoted specification
A promoted `openspec/specs/<capability>/spec.md` SHALL have a human-written
`## Purpose` explaining what the capability is for. This prose carries no
SHALL and is outside canon. The archiver's `TBD - created by archiving
change <X>. Update Purpose after archive.` and a bare `TBD` or `TODO`
SHALL NOT stand in for a Purpose. Authors SHALL replace a placeholder
directly in the promoted spec and SHALL NOT attempt the repair through a
delta.

#### Scenario: A capability is archived and its Purpose is never written
- **WHEN** a promoted specification's `## Purpose` still carries the sentence the archive act writes, or a bare `TBD`/`TODO` in its place
- **THEN** the specification does not satisfy this requirement
- **AND** the defect is the promoted specification's, not the archiving change's, and is repaired wherever it is found rather than by reopening that change

#### Scenario: The repair is attempted through a delta
- **WHEN** a change proposes a `## Purpose` in a spec delta over a capability that already exists
- **THEN** that Purpose is read by nothing at archive time and the placeholder survives
- **AND** the conformant repair is an edit to the promoted `openspec/specs/<capability>/spec.md` itself

#### Scenario: A Purpose is replaced
- **WHEN** a placeholder Purpose is replaced by written prose
- **THEN** no requirement, scenario, or lifecycle status is altered by that edit
- **AND** no canon unit leaves the specification, so no `Removed from canon by` marker is owed
