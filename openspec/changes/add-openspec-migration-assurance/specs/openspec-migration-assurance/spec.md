# OpenSpec migration assurance

## Purpose

Give factory maintainers reproducible evidence that an OpenSpec upgrade preserves requirements, approval records and local behavior.

## ADDED Requirements

### Requirement: Compare immutable inputs

The tool SHALL compare two identified Git commits without writing either source and SHALL identify changes to tracked customizations, historical evidence, task completion, provenance and approval records.

#### Scenario: A customization disappears

- **WHEN** a migration removes a tracked template or changes a pinned workflow
- **THEN** the report identifies the path and blocks the comparison

### Requirement: Trace behavior across revisions

The tool SHALL trace original requirements and scenarios to their proposed counterparts and SHALL hold altered meaning for independent review. Missing behavior, ambiguous matches and changed approval evidence SHALL block the comparison.

#### Scenario: A named scenario weakens an approval rule

- **WHEN** the scenario keeps its title but loses a human approval condition
- **THEN** the report identifies the change even when both CLIs accept it

### Requirement: Rehearse a candidate without promotion

The tool SHALL use verified CLI manifests, run strict checks and compare disposable archive outcomes. The report SHALL distinguish technical mismatches from review questions. No result grants release authority.

#### Scenario: A candidate drops a clause during archive

- **WHEN** both versions accept a change but the candidate drops text from the resulting spec
- **THEN** the comparison blocks and records the different outputs

#### Scenario: The comparison is clean

- **WHEN** the validation, preservation and archive checks agree
- **THEN** the report records the technical result and leaves the active pin unchanged
