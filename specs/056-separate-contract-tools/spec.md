# Feature Specification: Separate the shared contract tools

**Feature Branch**: `056-separate-contract-tools`

**Created**: 2026-12-30

**Status**: Draft

**Input**: The ratified change
[`separate-shared-contract-tools`](../../openspec/changes/separate-shared-contract-tools/proposal.md),
tasks 2.1 to 2.6. The owner asked for it on 2026-12-30: build the shared reader and release tool as
a draft pull request, with no release and no contract moves.

The ratified rules decide what must be true. This document says how each one is shown to be true.

## User Scenarios & Testing

### User Story 1 - Use the reader without the Hermes code (Priority: P1)

A component that takes over a contract family copies the file reader and nothing else from
openXfactory. Code that still uses the old names keeps working and is told the new ones.

**Why this priority**: Every later move depends on it.

**Independent Test**: Copy `scripts/contract_files/` and an empty `scripts/__init__.py` into an empty
folder, then load a contract file and read an exact file from Git.

**Acceptance Scenarios**:

1. **Given** a folder with only the reader, **When** a checker loads a file, **Then** it works.
2. **Given** code that imports an old name, **When** it runs, **Then** it gets the same module and a
   visible warning with the new name, and errors are caught across both names.
3. **Given** openXfactory code that uses an old name, **When** the tests run, **Then** one fails and
   names the file.
4. **Given** a shared tool that imports family code, **When** the tests run, **Then** one fails and
   names the import.

### User Story 2 - Check a release without the Hermes code (Priority: P1)

A maintainer checks a release candidate, a realized release or the supported factories with the
release command alone.

**Why this priority**: These checks must survive the Hermes move.

**Independent Test**: Run the three new subcommands on a passing and a failing repository and compare
the findings with the Hermes command. Confirm that no family code was loaded.

**Acceptance Scenarios**:

1. **Given** a passing or failing repository, **When** both commands check it, **Then** the release
   and factory findings are the same.
2. **Given** no way to find the factory repositories, **When** a candidate is checked, **Then** the
   command stops with exit code 2, as the Hermes command does.
3. **Given** any option that exists today, **When** it runs before and after this change, **Then**
   the output and exit code are the same.

### User Story 3 - Find a missing shared file before a move (Priority: P2)

A maintainer who prepares a move sees at once which shared files a family needs.

**Why this priority**: A missing file would otherwise appear only after the move.

**Independent Test**: Remove one registered file from the test's folder and see the test fail for
the families that need it.

**Acceptance Scenarios**:

1. **Given** a family's own files, the registered shared files and its written exceptions, **When**
   its checkers run in a separate folder, **Then** the output and exit code match the full
   repository.
2. **Given** an exception that is no longer needed, **When** the test runs, **Then** it fails and
   names the exception.
3. **Given** a registered file that changed, **When** its digest did not, **Then** the manifest check
   fails and names the file.

### User Story 4 - Trust the results that were already recorded (Priority: P2)

A reviewer can see that old releases still give the same result and that the database results come
from a real run.

**Why this priority**: The change edits the tool that judges every release.

**Independent Test**: Compare `verify-commit` for every published release before and after. Run the
PostgreSQL 15 and 16 tests.

**Acceptance Scenarios**:

1. **Given** each published release, **When** `verify-commit` runs at its own commit with the old and
   the new code, **Then** the output and exit code match.
2. **Given** the reader's new path in the database file list, **When** the tests run on PostgreSQL 15
   and 16, **Then** they pass and the script writes the new results.

### Edge Cases

- An old name is imported with `import a.b`, `from a import b`, `from a.b import c`, a relative
  import or `importlib`. All must return the same module.
- A test replaces a function through the old name. The new name must see the replacement.
- A shell script holds Python code that imports the reader. The search must cover it.
- A checker passes but skips a check because a file is missing. The output comparison must catch it.
- A family's file list and another family's list claim the same file. The test must refuse it.

## Requirements

### Functional Requirements

- **FR-001**: The reader is in `scripts/contract_files/` and the release tools are in
  `scripts/contract_release/`. File names, function names and error codes do not change.
- **FR-002**: Each of the four old modules returns the new module itself and gives a `FutureWarning`
  that states the new name.
- **FR-003**: No other Python file or shell script in the repository uses an old name.
- **FR-004**: Neither folder, nor the release command, imports family code, directly or later.
- **FR-005**: The release command gains `verify-candidate`, `verify-realization` and
  `verify-factories`. Each reports the same release and factory findings as the Hermes command.
- **FR-006**: Every option that exists today keeps its output and exit code.
- **FR-007**: The release list gains exactly the six files in the two folders, and only where the
  folders exist.
- **FR-008**: The 15 files in the
  [design](../../openspec/changes/separate-shared-contract-tools/design.md#register-these-files)
  have a manifest entry with a digest and the families that need them.
- **FR-009**: One tracked file lists the files of all seven families, the exceptions and the
  stand-in, each with a reason. The run-alone test uses it.
- **FR-010**: The database file list names the reader's new path, and the results come from a real
  run on PostgreSQL 15 and 16.
- **FR-011**: The documents named in task 2.6 of the ratified change match the new state.

## Success Criteria

- **SC-001**: `verify-commit` gives identical results for all published releases.
- **SC-002**: Five of the seven families match the full repository with no exception. Avatar and
  Hermes match with their written exceptions.
- **SC-003**: The required test suite passes with the number of skipped tests unchanged.

## Out of scope

No contract moves. No release is cut, and no version number is chosen. The supported factories list,
its schema and its examples stay where they are. The release rules, the component checks and the 33
older releases that fail today's check are separate changes.

## Assumptions

- The pull request stays a draft until the owner approves the release that it lands in and the
  planned removal of the old names (tasks 3.1 and 3.2 of the ratified change).
- The changelog entry belongs to the release cut, because entries there are written per version.
