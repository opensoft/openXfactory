## MODIFIED Requirements

### Requirement: Public components preserve contract and operational authority

The reference stack SHALL retain ownership of domain-neutral interfaces,
compatibility policy and versioned releases. Components SHALL consume shared
interfaces by immutable release identity with verified contents. The public
build SHALL use only approved public inputs and synthetic fixtures. It SHALL
exclude operational data, private history, domain-specific decisions, machine
credentials, provider bindings and install procedures.

**Modified over `split-factory-components`'s addition by let-openplanner-own-its-formats (2026-12-31):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text, and the exception that `move-contracts-to-components` added, which reads: A component SHALL own each contract family that has moved to it under this specification. The reference stack SHALL keep ownership of every other domain-neutral interface, of the compatibility policy and of the versioned release that consumers pin. This change adds one more exception. openPlanner SHALL own its own formats, as [the requirement below](#requirement-openplanner-owns-its-own-formats) defines them.

#### Scenario: No private access is available
- **WHEN** an independent contributor tests a component using only its public inputs
- **THEN** its offline conformance checks run without a private token or a live worker

#### Scenario: A domain checks compatibility
- **WHEN** a domain checks an incoming component revision
- **THEN** the domain retains its current contract selection and compares the candidate separately
- **AND** no domain content is published or authority delegated as a side effect

#### Scenario: A component owns a moved family
- **WHEN** a contract family has moved to a component
- **THEN** the component publishes that family and the reference stack selects an exact version of it
- **AND** the component gains no right to approve, dispatch, operate a service or change a domain's pin

## ADDED Requirements

### Requirement: openPlanner owns its own formats

**openPlanner's own formats** are the formats in which openPlanner writes down a responsibility, a
mission, a plan, a task and an estimate, and the interface through which its connectors read and
write tasks. openPlanner SHALL define, version and publish them. It SHALL NOT need an approval from
openXfactory or its owner for that, also when it is unclear whether a part belongs there. They SHALL
NOT count as contracts that several components use.

The factory's own contracts SHALL keep the home that the other rules give them. Among them are:

- a job request, a permit, and the records of approvals, attempts and results between parts of the factory
- roles, authority, required checks and who may approve what
- a field or a rule that only a factory or one domain needs

**A value in an openPlanner format SHALL NOT count as a factory approval, role, permit, required
check, job request, attempt or result,** whatever its name is. Every part of the factory SHALL read
those only from the factory's own records.

#### Scenario: openPlanner is used without a factory
- **WHEN** someone uses openPlanner's plan format in a product that has nothing to do with openXfactory
- **THEN** they need only openPlanner's release, and nothing from openXfactory

#### Scenario: A plan says that it is approved
- **WHEN** a plan in openPlanner's format carries the status "approved", and the factory's records hold no approval
- **THEN** no part of the factory treats the plan as approved

#### Scenario: A plan needs a certain approver
- **WHEN** a domain needs a rule that only a clinician may approve a certain kind of plan
- **THEN** that rule is a factory or domain contract, and openPlanner's format does not define it

### Requirement: The factory uses openPlanner's formats at a version it has tested

openXfactory SHALL use openPlanner's formats only from a published openPlanner release that it has
selected. One part of the factory mounts openPlanner, and that part's own pin SHALL be the only
place that chooses the commit. openXfactory SHALL keep a **file record** under `contracts/`. It
SHALL give that commit as a derived value, marked as such and read from the mounting part's pin. It
SHALL also give the path and digest of every format file that the factory uses, and of every file of
the checker that openPlanner publishes for them. A check SHALL refuse a record whose commit differs
from that pin. The file record SHALL be the contract file that an openXfactory release lists for
openPlanner. The release SHALL NOT list openPlanner's files themselves, and the sources file of the
release rules SHALL NOT name them. A new openPlanner release SHALL change nothing in the factory
until it is selected.

The rules for moved contract families SHALL NOT apply to openPlanner's formats. These SHALL apply
instead, and SHALL bind only what openXfactory selects, never what openPlanner publishes:

1. **Cases.** openXfactory SHALL keep a list of cases for the formats, each with the digest of its
   input and its expected result. It SHALL include every example that the selected version publishes
   for the formats, at least one accepted and one refused case for each format, and a refused case
   for each limit that the factory relies on. An example that cannot be tested SHALL block the
   selection.
2. **Test.** openXfactory's own CI SHALL check every digest first, and SHALL then give each case to
   the checker from the pinned commit. A case without an answer SHALL count as failed.
3. **Changes.** A pull request that selects another version SHALL list every format file and checker
   file that differs, and SHALL run the checker that was selected before as well. A check SHALL
   compare that list with the real differences.
4. **Approval.** The owner SHALL approve, on the record in openXfactory, each changed format or
   checker file, each case that is changed or removed, and each case for which the two checkers
   answer differently.
5. **First selection.** There is no earlier checker, so the owner's approval of the whole selection
   SHALL take its place.
6. **Release.** An openXfactory release SHALL NOT be published unless the cases pass on its exact
   commit.

Here, **the owner** is the openXfactory repository owner, who ratifies its changes.

The first selection SHALL wait until the checks for these rules are required in openXfactory, and
until the code owners file there names the owner for the file record, the cases and the code of the
checks. A selected version whose file record or case list is missing SHALL fail the checks.

The first selection SHALL also wait for a separate approved change to the component tree that says
which one part mounts openPlanner, and until an openXfactory release can list the file record. Every
other part SHALL use the version in the file record. A domain factory SHALL use the one in the file
record of the openXfactory release that it pins, so a newer release changes nothing for it until it
moves. A check SHALL refuse a second pin, and a copy whose digests differ from that file record.

#### Scenario: openPlanner drops a limit that no case covers
- **WHEN** a new openPlanner release no longer requires a limit on a task, and every case still passes
- **THEN** the selecting pull request must list that file as changed
- **AND** it is refused until the owner's approval is on record

#### Scenario: openPlanner makes a breaking change
- **WHEN** openPlanner publishes a version that existing factory plans do not fit
- **THEN** the factory stays on its selected version, and no consumer is affected

#### Scenario: The case list disappears
- **WHEN** a pull request removes the cases while a version is still selected
- **THEN** the check fails

#### Scenario: A domain factory picks its own version
- **WHEN** a domain factory pins openPlanner itself, or keeps a copy that differs from the file record of its openXfactory release
- **THEN** the check refuses that pin or copy

### Requirement: A selected openPlanner version works without the factory

At each selection, openXfactory's CI SHALL check out the selected openPlanner commit without
openXfactory. The whole run SHALL have no secret and no right to write to a repository. It SHALL
check the digests, and install only what openPlanner's own lock file names. It SHALL then run
openPlanner's own tests of its formats and the published checker with no network connection. The
version SHALL be refused when a test fails, when a format file, the checker or the lock file names
the openXfactory repository or one of its schema identifiers, or when one of them is a copy of an
openXfactory contract file.

#### Scenario: openPlanner starts to need the factory
- **WHEN** a schema in a new openPlanner release refers to a file that only openXfactory has
- **THEN** the version is not selected

### Requirement: A factory profile only adds checks

Where the factory needs more than openPlanner's formats give, it SHALL publish a **profile**. The
profile SHALL start in openXfactory. A domain MAY add its own stricter one in its own repository.

A plan in the factory SHALL first pass the check of the selected openPlanner version, unchanged, and
then the check of the factory profile, and then the check of its domain's profile when the domain
has one. A profile SHALL NOT replace, skip or change the result of an earlier check. So a profile
can refuse a plan, and can never accept one that openPlanner's format refuses.

A profile's own fields SHALL be kept only in a place that openPlanner's format sets aside for such
additions, or in a separate factory record that names the plan by its identifier, version and
digest. A profile SHALL NOT use another field of the format for a different purpose. A missing
feature SHALL be proposed to openPlanner only when it is also useful without a factory.

#### Scenario: The factory's limit is stricter
- **WHEN** a plan passes openPlanner's check and breaks a limit in the factory profile
- **THEN** the factory refuses the plan

#### Scenario: A profile would allow more
- **WHEN** openPlanner's check refuses a plan
- **THEN** the factory refuses it, whatever a profile says

#### Scenario: The format has no place for additions
- **WHEN** the selected version of the format allows no extra fields
- **THEN** the factory keeps its fields in a separate record that names the exact version of the plan
