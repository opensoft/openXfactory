## ADDED Requirements

### Requirement: Shared contract tools belong to no family

openXfactory SHALL keep two kinds of shared tools outside every contract family:

- **The reader** loads contract files strictly and reads exact files from Git. It SHALL work with no
  other openXfactory code present.
- **The release tools** build and check a contract release, and check the supported factories. They
  MAY use the reader.

Neither SHALL import code from a contract family. The release command SHALL be able to check a
release candidate, a realized release and the supported factories without loading a family's code.
It MAY gain new options for this. Separating the tools SHALL NOT alter the output or exit code of an
option that exists in any command.

The old names in the Hermes package SHALL return the same modules as the new ones and SHALL give a
warning that Python shows by default. They SHALL work until a breaking release that the owner
chooses. The versioning policy's list of deprecations and the changelog SHALL give the new names and
the planned removal. Code in openXfactory SHALL use the new names, except the test of the old ones.

#### Scenario: A component takes the reader
- **WHEN** a component copies the reader and none of the Hermes code
- **THEN** its checker can load contract files and read exact files from Git

#### Scenario: Someone uses an old name
- **WHEN** a consumer imports the reader or the release tool by its old name
- **THEN** it gets the same module and a warning that gives the new name
- **AND** an error raised through one name is caught through the other

#### Scenario: A shared tool reaches into a family
- **WHEN** a change makes the reader or a release tool import code from a contract family
- **THEN** a test fails and names the import

#### Scenario: A recorded result depends on a tool that moved
- **WHEN** a recorded test result stores the digest of a shared tool that has moved
- **THEN** the tests run again with the new path in their file list before the change lands
- **AND** nobody edits the recorded result by hand

### Requirement: The supported factories list stays in openXfactory

The list of supported factories, its schema, its failing examples, its check and the tests of that
check SHALL stay in openXfactory when the Hermes family moves. They MAY keep their current paths
until then.

Before the Hermes family moves, all of them SHALL work without any file of that family, and no index
of that family SHALL list them. The schema SHALL accept and refuse the same documents as before, and
every failing example SHALL still fail with the same error.

#### Scenario: Hermes is ready to move
- **WHEN** the move of the Hermes family is proposed and the list, its schema, its examples or its tests still need a Hermes file
- **THEN** the move is refused until they stand on their own

#### Scenario: A release is checked after Hermes has moved
- **WHEN** openXfactory checks the supported factories before publishing a release
- **THEN** it reads the list, the schema and the check from its own repository

### Requirement: A shared file is registered before a component copies it

The openXfactory manifest SHALL have an entry with a digest for each shared file that a family's
checkers need in their new home, whether they import it, run it, open it or only require it to
exist. An entry that is added or edited for this purpose SHALL name the families that need the file.
Until the first release under release rules that cover the tested set, an entry alone SHALL NOT add a
file to the release list.

A test SHALL run the checkers of each family that has not moved in a separate folder, which MAY be a
Git repository. The folder SHALL hold only the family's own files, the registered shared files and
what the two lists below allow. A registered file of another family is not a shared file. The output
and the exit code SHALL match a run in the full repository, including every note and warning, apart
from folder names and other values that change on every run. A tracked list SHALL name each family's
files.

Two written lists MAY allow for what is not settled yet, and each entry SHALL give a reason:

- **Exceptions** name a file that a family still needs and that is not a registered shared file. The
  test SHALL add the file, and SHALL fail when the output is the same without it.
- **Stand-ins** name code that finds a component from outside and will not be needed inside it. The
  test MAY replace that code with a tracked stand-in that only finds the component, and MAY add the
  component to the folder.

The proposal that moves a family SHALL run the family's tests in the same way and SHALL leave no
exception or stand-in for that family.

#### Scenario: A checker starts using another shared file
- **WHEN** a change makes a checker's output depend on a file that is neither the family's own, nor a registered shared file, nor an exception
- **THEN** the test fails for that family

#### Scenario: A checker skips a check without failing
- **WHEN** a missing file makes a checker skip a check and pass with an extra note
- **THEN** the test fails, because the output differs

#### Scenario: A family with exceptions is ready to move
- **WHEN** the move of a family is proposed and an exception or stand-in still names that family
- **THEN** the move is refused until each one is settled

#### Scenario: A registered file changes
- **WHEN** a pull request edits a registered file and leaves its digest unchanged
- **THEN** the manifest check fails and names the file
