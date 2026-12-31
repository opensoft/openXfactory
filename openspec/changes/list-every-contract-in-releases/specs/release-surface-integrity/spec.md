## ADDED Requirements

### Requirement: A release lists every contract file it offers

This requirement and the four that follow it here SHALL apply from the release in which they are built.
Every earlier release SHALL keep the rules and the results that it was published with.

Three terms are used here and in the requirements that follow:

- **The list** is the release digest inventory at `contracts/releases/<tag>.digests.yaml`.
- **The earlier rules** are the rules that the release tool uses to choose the members of the list
  just before this requirement is built. They include the shared tools that
  `separate-shared-contract-tools` adds. Once a breaking release has removed a family's old locations,
  the earlier rules SHALL neither choose nor require its old paths.
- **The sources file** is one openXfactory file that says which contract families a component holds.
  The code owners file SHALL name the owner for it, so that the owner reviews every change to it.

The list SHALL hold one entry for each file below at the release commit, and for no other. Only an old
copy that an entry gives as another name has none.

1. every file under `contracts/`, except the list of any release
2. every other openXfactory file that the manifest registers, on its own or as part of a folder
3. every other file that the earlier rules choose
4. every file of a contract family that a component holds

For each family in a component, the sources file SHALL name the component, every folder that holds the
family's contracts or examples, every checker, and every other file of the family that was listed
before it moved. The list SHALL include every tracked file that these hold. A component SHALL NOT
decide what the list holds. An entry SHALL keep its ID when its file moves, unless the file at the old
path keeps its own entry.

#### Scenario: A contract is in no manifest entry
- **WHEN** a file is under `contracts/` at the release commit and nobody registered it in the manifest
- **THEN** the release lists it all the same

#### Scenario: A component adds a file to a family
- **WHEN** openXfactory selects a component version with a new file in a folder that the sources file names
- **THEN** the next release lists that file

#### Scenario: Someone shortens the sources file
- **WHEN** a change removes a folder of a family from the sources file
- **THEN** the change needs the owner's review

#### Scenario: An earlier release is checked again
- **WHEN** a release that was published before this requirement is checked
- **THEN** it gives the same result as before

### Requirement: Every listed file is strict or marked

A **strict** file SHALL change only together with a release. A **marked** file MAY change between
releases, and its entry SHALL carry a mark that says so. The three editorial members keep their own
rule.

When a file is first listed, it SHALL be strict if the earlier rules choose it, and marked otherwise. A
new file in a family that a component holds SHALL be strict if any file of that family is strict. A
file SHALL keep its kind in later releases, also when its family moves, with two exceptions:

- A marked file SHALL become strict when the earlier rules start to choose it, or when an approved
  change makes it strict.
- A strict file SHALL become marked only when the owner approves it.

The sources file SHALL record each approved change of kind, with the file's path and the change that
approved it.

#### Scenario: Someone loosens a strict file
- **WHEN** a release marks a file that was strict in the release before it, and the sources file records no approval
- **THEN** the release tool refuses the list

#### Scenario: A strict family moves
- **WHEN** a component version that changes strict files is selected after the family moved
- **THEN** those files need a release, as they did before the move

### Requirement: A release names the exact source of a file held elsewhere

This requirement SHALL apply to every listed file whose content is in another repository, including
the files that openXdox and openDox already hold.

**Where it is.** The entry SHALL give the file's path in an openXfactory checkout with every submodule,
and the folder where its repository is checked out. For that repository, and for each one on the way to
it, the list SHALL give the folder, the repository's name and the exact commit once.

**Which commit.** The commit SHALL be the one that the release commit selects. openXfactory's own
submodule entry and pin give it for a component that openXfactory selects directly. The parent's
submodule entry and pin give it for any other repository, and the list SHALL then name the parent. A
submodule entry and its pin SHALL agree. A repository SHALL stay readable at every commit that a
published list gives.

**Old copies in openXfactory.** While a moved contract or example has a copy at its old path, the copy
SHALL have the same content and file mode as the moved file. The entry SHALL give the old path as
another name, and the copy SHALL have no entry of its own.

Any other listed file that stays at its old path, such as an old checker, SHALL also be another name
when its content and file mode are the same. When they differ, it SHALL keep its own entry and ID, and
the moved file SHALL have an entry with a new ID.

**Shared copies in a component.** A component's copy of a shared openXfactory file SHALL have no entry.
It SHALL count as a copy only when the release that the component names for it lists the same content.
The list SHALL name every such copy that differs from this release's own file, with that earlier
release.

#### Scenario: A component holds a contract
- **WHEN** a consumer looks up a contract that a component holds
- **THEN** the release gives its path, its digest, the repository and the exact commit
- **AND** the consumer needs no other pin to find and check the file

#### Scenario: A component is reached through another
- **WHEN** a release lists the ring rules that omniGate holds
- **THEN** the omniGate commit comes from the component that selects omniGate
- **AND** the list names that component as the parent

#### Scenario: An identical copy is still at the old path
- **WHEN** a moved contract still has its copy at the old path
- **THEN** the release has one entry for the contract, which gives both paths

#### Scenario: Someone edited the old copy of a contract
- **WHEN** a contract at an old path differs from the moved file
- **THEN** the release tool refuses the release and names both paths

#### Scenario: An old checker differs from the new one
- **WHEN** a checker is kept at its old path and differs from the component's checker
- **THEN** each checker has its own entry and its own ID

#### Scenario: A component calls its own file a copy
- **WHEN** a component names a file as a copy of a shared file, and the named release does not list that content
- **THEN** the release tool refuses the release and names the file

### Requirement: The release tool refuses a wrong or shortened list

The release tool SHALL refuse a list that has any of these:

- a missing, extra or repeated entry
- a repeated ID
- a wrong digest, file mode, type, mark or other name
- a commit that the release commit does not select
- a missing, extra or wrong row for a shared copy that differs

It SHALL also compare the list with the list of the release before it. A path is dropped when the new
list gives it neither as an entry nor as another name. The tool SHALL refuse a release that drops a
path, unless that release's own changelog entry names the path. It SHALL refuse a release that drops
another name, unless the release is a breaking one. The first release under this requirement drops the
old paths of the files that openXdox and openDox hold, so its changelog entry SHALL name them.

When the tool cannot read a listed repository at its commit, it SHALL stop and name the repository and
the command that fetches it. It SHALL NOT report the files as missing or changed.

#### Scenario: The list names a commit that nobody selected
- **WHEN** the list gives a newer commit for a component than the release commit selects
- **THEN** the release tool refuses the list

#### Scenario: A contract disappears quietly
- **WHEN** a contract was deleted since the last release, and only an older changelog entry names its path
- **THEN** the release tool refuses the release and names the path

#### Scenario: An old name is dropped too early
- **WHEN** a release that is not a breaking one no longer gives an old path that the release before it gave as another name
- **THEN** the release tool refuses the release

#### Scenario: A component repository cannot be read
- **WHEN** the release tool cannot read a listed repository at its commit
- **THEN** it stops with a dependency failure that names the repository and how to fetch it
- **AND** it reports none of that repository's files as missing

### Requirement: The release tag names the test run of the tested set

Before a release tag is published, every component commit in the list SHALL be on the published `main`
branch of its repository. Every condition for publishing in `factory-component-assembly` SHALL be met
too, including that no weaker rule waits for the owner's approval.

Once a family has moved, the release SHALL have the passing run that `factory-component-assembly`
requires under "openXfactory publishes one tested set". The run SHALL use the exact release commit. The
message of the annotated tag SHALL give the address of the run. For each moved family it SHALL also
give the commit that the list gives for its component, the number of cases in its minimum list and the
number that passed. Both numbers SHALL equal the number of cases in the minimum list at the release
commit. For the ring rules, the message SHALL instead give the address of the passing result that their
own change requires.

A published tag is never changed. So the release tool SHALL check the message, and confirm each run and
result that it gives, before the tag is published. It SHALL check the message again on the published
tag. A release that was published with a wrong record SHALL be replaced by a later release.

#### Scenario: The run tested another commit
- **WHEN** the run passed on a pull request, and the merge then created a different release commit
- **THEN** the release waits for a passing run on that release commit

#### Scenario: The tag message leaves out a family
- **WHEN** the prepared tag message gives no result for one moved family
- **THEN** the release tool refuses it before the tag is published, and names the family

#### Scenario: A component commit is only on a branch
- **WHEN** the list gives a component commit that is not on the published `main` branch of its repository
- **THEN** the release tag is not published

#### Scenario: No family has moved yet
- **WHEN** a release is cut under this requirement before the first move
- **THEN** its tag needs no test record
- **AND** the component commits in its list are still checked against published `main`

## MODIFIED Requirements

### Requirement: The declared bundle describes the release surface
The contract bundle a repository DECLARES at a commit SHALL describe that
commit's release surface. Concretely: for every member of the declared
bundle's release digest inventory, the blob at that commit SHALL match the
digest the inventory records, except for the EDITORIAL MEMBERS named below
between cuts.

THE EDITORIAL MEMBERS are `contracts/CHANGELOG.md`, `contracts/manifest.yaml`
and `contracts/README.md` — the three inventory members that legitimately
move between releases, because a change that touches no contract still records
itself in the changelog and still updates a consumption rule or a per-file
digest. Drift confined to them is an EXPECTED, BOUNDED state that the next cut
re-baselines, and it SHALL NOT be reported as a defect.

Drift in ANY OTHER member is a defect: a normative contract's bytes moved
while the repository continued to declare a bundle that describes different
bytes, so the declared version no longer identifies what a consumer would
receive. This is the same defect the `contract-v1.36` cut carried — its
`contract_bundle_version` was left at the previous release, so the tree was
measured against the wrong inventory — and that case is detectable by this
rule at the commit, before any tag is published.

This requirement states the OBLIGATION only. Whether and how it is CHECKED is
`doc-health`'s to define, in the same by-reference relationship the tag-hygiene
family already has with `document-lifecycle`'s marker grammar. Nothing here
requires a gate, a severity, or a report section.

THE EDITORIAL SET IS EXACTLY THREE MEMBERS and `contracts/README.md` is one of
them by ruling (Brett, 2026-08-24), not by observation: it had not drifted in
the window measured, so its inclusion is a decision about what may legitimately
move between cuts rather than a description of what has.

A published annotated tag is NOT the reference point, deliberately: a declared
bundle need not have one. `contract-v1.33`, `contract-v1.35` and
`contract-v1.39` were each recorded in the changelog and the manifest with no
published tag for weeks — the state this rule was written against — so a rule
anchored on a tag would have been unevaluable for them; they were
retro-published on 2026-08-25 (PR #333), and the rule stands on the general
fact rather than on those three. The inventory FILE at the commit is the
reference, and it is present whenever the bundle is declared.

**Modified by `list-every-contract-in-releases`:** the text above is unchanged, and this
paragraph is added. From
the release in which "A release lists every contract file it offers" is built, a listed file can be
marked as one that may change between releases. A changed marked file SHALL count as an expected state
between cuts, and the next cut SHALL record it. Wherever this requirement or a scenario above says "any
other member" or "a non-editorial member", it SHALL mean one without the mark. The editorial set stays
exactly three. Deleting a listed file SHALL stay a defect until the next cut, marked or not.

For a file in another repository, "the blob at that commit" SHALL mean the file at the commit that the
checked commit selects. When an entry gives another name, the file at that name SHALL match too. A
commit SHALL NOT hold an inventory for a later version than the one it declares.

#### Scenario: A normative contract drifts from the declared bundle
- **WHEN** a commit declares a bundle and a non-editorial member of that bundle's inventory does not match its recorded digest at that commit
- **THEN** the declared bundle no longer describes the release surface and the condition MUST be reportable as a defect
- **AND** the remedy is a release cut through the bundle realization order, never a hand-edit of the inventory to match the tree

#### Scenario: Only the editorial members have moved
- **WHEN** the only members differing from the declared bundle's inventory are the changelog, the manifest and the README
- **THEN** the state is expected between cuts and MUST NOT be reported as a defect
- **AND** the next release cut re-baselines the inventory as part of the realization order

#### Scenario: A cut forgets to advance the declared bundle
- **WHEN** a release candidate updates contract files but leaves `contract_bundle_version` naming the previous bundle
- **THEN** the changed contracts appear as non-editorial drift against that previous bundle's inventory, and the condition is detectable at the commit rather than only at tag-verify time

#### Scenario: The declared bundle was never tagged
- **WHEN** the declared bundle has no published annotated tag
- **THEN** the obligation is still evaluable, because the reference is the inventory file recorded at the commit rather than a tag

#### Scenario: A marked file changes between releases
- **WHEN** a marked file differs from the digest that the declared bundle records
- **THEN** the state is expected and MUST NOT be reported as a defect
- **AND** the next release cut records the new content

#### Scenario: A listed file is deleted between releases
- **WHEN** a commit no longer holds a file that the declared bundle lists
- **THEN** the condition MUST be reportable as a defect, marked or not

#### Scenario: A new component version is selected between releases
- **WHEN** a merged pull request selects a component version that changes listed files
- **THEN** a changed marked file is an expected state, and a changed file without the mark is a defect until the next release cut
