## MODIFIED Requirements

### Requirement: Public components preserve contract and operational authority

The reference stack SHALL retain ownership of domain-neutral interfaces,
compatibility policy and versioned releases. Components SHALL consume shared
interfaces by immutable release identity with verified contents. The public
build SHALL use only approved public inputs and synthetic fixtures. It SHALL
exclude operational data, private history, domain-specific decisions, machine
credentials, provider bindings and install procedures.

**Modified over `split-factory-components`'s addition by move-contracts-to-components (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds one exception. A component SHALL own each contract family that has moved to it under this specification. The reference stack SHALL keep ownership of every other domain-neutral interface, of the compatibility policy and of the versioned release that consumers pin.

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

### Requirement: A contract family moves to one component as a whole

Each contract family SHALL have one home, which is openXfactory until its move has landed. These
are the homes after a move:

- **openXmind:** review councils, intent compliance, the Hermes runtime and overlay contracts, and
  the learning records. The learning records are the crystallizer, capability steward, pattern
  ledger and derived model families.
- **openXmesh:** the memory gateway and the avatar families.
- **openXmuscle:** the Omnigent contracts.

The proposal for a move SHALL list every file of the family as moving, staying or shared, with a
reason for each file that does not move, and checks SHALL use that list. A check SHALL also search
openXfactory for the family's folder names, schema identifiers and imports, to find files that the
list leaves out.

The family's contracts, examples, canonical specs, checker and tests SHALL move together. Contracts,
examples and specs SHALL go to the component's spec leg. Checkers, tests and reference code SHALL go
to its code leg. The move SHALL record the source commit and digest of every file and SHALL NOT
change a contract, an example or a schema's identifier. It MAY restate owner names and paths in the
family's specs, and the way its checkers, tests and other code find files. The proposal SHALL list
each restatement, and nothing else SHALL differ.

These SHALL stay in openXfactory:

- Change history, workflow and merge policy, role definitions, and contracts that several
  components use. The Hermes job envelope, job event and job run schemas are among them.
- The release tools, the file reader they share with the checkers, and the list of supported
  factories that openXfactory tests before it publishes, with the checker for that list.
- Every test that covers several components at once. The headless profile stays for this reason,
  except for parts that concern one component alone.

The ring rules SHALL follow `give-omnigate-its-own-triad` only. Of the requirements added here, only
the tested set applies to them, and the passing result that their own change requires, for the
listed commit against the newest minimum list, SHALL count as their run.

A component SHALL NOT read a sibling's contracts and SHALL NOT mount openXfactory.

#### Scenario: One family moves
- **WHEN** the owner approves the move of one family and it lands
- **THEN** every file listed as moving is edited only in the owning component
- **AND** every family that has not moved stays where it was

#### Scenario: A file is missing from the list
- **WHEN** the search finds a file of the family that is not listed as moving, staying or shared
- **THEN** the check refuses the move and names the file

#### Scenario: A family needs a sibling's contract
- **WHEN** a contract or checker in one component reads a contract that a sibling component owns
- **THEN** the component's check refuses it until the common part is a shared contract in openXfactory

### Requirement: A family moves only when its new home is ready

In this specification, **the owner** is the openXfactory repository owner, who ratifies its changes.
Editing a code owners file SHALL NOT change who that is. The owner SHALL approve each move on its
own. A move SHALL NOT land until all of these are true:

1. **The new home is protected as well as the old one.** In each repository that will hold the
   files, those files and the code owners file itself have a named code owner whose review is
   required. Required checks run the family's tests. Every file that no automated approval could
   clear in openXfactory has the same protection there. So do the component's pin and gitlink in
   openXfactory.
2. **The checks here can stop a merge.** The check that verifies component selections is a required
   check in openXfactory. The code owners file there names the owner for the component pins, the
   minimum lists, the tested set and itself.
3. **The release rules allow it.** A separate approved change has updated the versioning policy, the
   release inventory schema and the canonical requirements on published bundle identity, the
   declared release surface and contract version pinning, so that a release can list files held by a
   component.
4. **The family is registered.** Every contract file of the family is in the openXfactory manifest
   with its own digest.
5. **The checker works in its new home.** With only the component's files and its registered copies,
   the checker gives the same output as in openXfactory, including every note and warning.
6. **No other change is in the way.** No other unarchived change, ratified or not, edits the
   family's specs, unless the owner has approved a record of how that change continues.

#### Scenario: The component repository has no code owner
- **WHEN** a move is proposed to a repository that names no code owner for the family's files
- **THEN** the move is refused until the protection is in place

#### Scenario: A check goes quiet in the new home
- **WHEN** a checker still passes in the component but no longer prints a note that it prints in openXfactory
- **THEN** the move is refused until the cause is found and the output matches

### Requirement: A move lands once and can be undone

A move SHALL land when openXfactory merges the pull request that selects the component version
holding the family and marks the family as relocating. Until then openXfactory SHALL be the only
home. The component's copy SHALL match its source, except for the listed restatements, and SHALL NOT
be published as canonical.

A move that is abandoned before it lands SHALL remove the component's copy. With the owner's
approval, a move that has landed MAY be reversed until the old locations are removed. The reversal
SHALL make openXfactory the home again, starting from the last selected content, SHALL remove the
component's copy, and SHALL NOT remove anything that a published release offers. After the old
locations are removed, a family that returns follows the requirements for a first move. So does a
family that goes to another component, or whose component is renamed or retired.

#### Scenario: Work stops halfway
- **WHEN** a component holds a copy of a family and the move is abandoned before it lands
- **THEN** the copy is removed and openXfactory stays the only home

#### Scenario: A landed move is reversed
- **WHEN** the owner reverses a move after a release has published new optional fields in that family
- **THEN** openXfactory becomes the home again with those fields still in place

#### Scenario: Someone edits the component's copy too early
- **WHEN** the component's copy differs from its source before the move has landed, and the difference is not a listed restatement
- **THEN** the check refuses the selection and names the file

### Requirement: openXfactory publishes one tested set

This requirement SHALL apply from the first release cut under the updated release rules that a move
needs. Until then, releases follow the rules in force.

Each openXfactory contract release SHALL list every shared contract file it offers, with its path
and digest. For a file that a component holds, it SHALL also give the repository and the exact
commit. Each contract SHALL appear once. While an old copy exists, the release SHALL give its old
path as another name for the same entry.

openXfactory SHALL publish a release only after a recorded run of its own CI has passed the minimum
list of every moved family at exactly the listed commits. That run SHALL also pass with the
release's own shared contracts in place of the components' copies. The release SHALL list each copy
that is older than its own.

openXfactory SHALL pin only the components it selects directly. It SHALL read the commit of a
component reached through another, such as omniGate, from that parent's pins, and SHALL record it as
a derived value.

Every consumer, including domain factories and install repositories, SHALL need only that one
release to find and check every shared contract. It SHALL NOT have to choose component versions
itself.

#### Scenario: A release is cut before the release rules change
- **WHEN** openXfactory cuts a release while the current versioning policy and inventory schema are still in force
- **THEN** that release follows them, and no family has moved under this specification

#### Scenario: A consumer checks its contracts
- **WHEN** a domain factory or install repository checks out its pinned openXfactory release with the listed components
- **THEN** it can verify every contract file against that release alone

#### Scenario: A component publishes a newer contract
- **WHEN** a component releases a new contract version that openXfactory has not selected
- **THEN** no consumer receives it and every existing pin stays valid

#### Scenario: A shared contract changes under a component
- **WHEN** a release changes a shared contract in a way that fails a family still using an older copy
- **THEN** openXfactory refuses to publish the release and names the family

### Requirement: A moved contract is judged from outside

openXfactory SHALL keep a **minimum list** of cases for each family that moves. The list SHALL exist
before the family is first selected, and SHALL include every example and every negative fixture that
the family has at that moment. Each case SHALL have the digest of its input and its expected result.
openXfactory's own CI SHALL run the list against the component's checker at the exact commit, never
from a copy inside the component. When a contract is added to a moved family, its cases SHALL join
the list in the pull request that selects the version holding it. When the list changes, the
selected version SHALL be tested again, and openXfactory SHALL NOT publish a release while it fails.

The owner SHALL approve, on the record in openXfactory, any change to a moved family that does one
of these:

- removes a case, or changes the input or expected result of a case
- removes or weakens a requirement, a schema constraint or a checker rule
- accepts an input that was refused before
- is a breaking change under the versioning policy

A pull request that selects a new component version SHALL list every requirement, schema and checker
file that differs from the selected version, and SHALL mark each change that needs this approval.
For each file without a mark, it SHALL say why none is needed. A check SHALL compare the list with
the real differences and SHALL refuse an incomplete one. A weakening that was not marked SHALL count
as not approved, even after the selection has merged. It SHALL be undone, or approved by the owner,
before the next release.

That pull request SHALL run the checker that was selected before it as well as the new one. If the
earlier checker refuses, the selection SHALL need the owner's recorded approval, which names the
difference. For a family's first selection, the earlier checker is openXfactory's own. An urgent fix
SHALL use the same path.

#### Scenario: A component loosens its own rule
- **WHEN** a component release accepts an input that the minimum list says must be refused
- **THEN** openXfactory refuses to select that release

#### Scenario: A requirement disappears but every case still passes
- **WHEN** a component release drops a requirement that no case covers
- **THEN** the selecting pull request must list the changed spec and mark the removal
- **AND** it is refused until the owner's approval is on record

#### Scenario: A weaker rule is not marked
- **WHEN** a merged selection turns out to have weakened a checker rule that its pull request did not mark
- **THEN** the change counts as not approved, and the next release waits until it is undone or the owner approves it

#### Scenario: A case is hollowed out
- **WHEN** someone replaces the input of a refusal case with one that would be refused for a simpler reason
- **THEN** the digest changes, and the change needs the owner's approval

#### Scenario: A valid addition fails the earlier checker
- **WHEN** a component adds an entry to a closed list and updates its checker, and the earlier checker refuses the new entry
- **THEN** the selection waits for the owner's recorded approval naming that entry, and is not refused for good

### Requirement: Old locations work until a breaking release

When a family moves, openXfactory SHALL keep all of these at their old paths:

- an identical copy of each contract and example, marked in the manifest as relocating
- a runnable copy of the checker, with everything it imports or reads
- every other file of the family that the release inventory lists

The old checker SHALL NOT need a component checkout that it did not need before the move, and SHALL
NOT be changed to warn about the move. openXfactory's CI SHALL run the old and the new checker on
the minimum list, and their results SHALL agree. An old copy of a moved file SHALL change only in a
pull request that selects a new component version.

Each release that marks a family as relocating SHALL state a removal target in the changelog, as the
versioning policy requires. When that target is reached and the old locations stay, the changelog
SHALL restate the target with the reason.

The old locations SHALL be removed in a breaking release that the owner chooses. That release SHALL
remove the old locations of every family whose removal target has been reached and that has been
published at both locations in at least one full minor release, and of no other family. Breaking
releases for other reasons MAY come before it. The changelog SHALL list each old path with its new
one.

#### Scenario: A consumer upgrades within the same major version
- **WHEN** a domain factory or install repository takes a release in which a family has moved
- **THEN** its paths and commands keep working without checking out any further component

#### Scenario: Someone edits an old copy
- **WHEN** a contract or example at an old path differs from the selected component version, or an old checker changes in a pull request that selects no new version
- **THEN** the check fails and names the file to edit in the component

#### Scenario: A family moved too recently
- **WHEN** the breaking release is cut before a family has had a full minor release at both locations
- **THEN** that family's old locations stay until a later breaking release
- **AND** the changelog restates its removal target with that reason
