## ADDED Requirements

### Requirement: A release lists every contract file it offers

This requirement SHALL apply from the first release cut under it. Every earlier release SHALL keep
the rules and the results that it was published with.

In this requirement, **the list** is the release digest inventory. **The earlier rules** are the
rules for its members that were in force when this requirement was ratified. The list SHALL hold one
entry for each of these files, and for no other:

1. every file under `contracts/` at the release commit, except the lists themselves
2. every file outside `contracts/` that openXfactory's manifest registers
3. every other file that the earlier rules list
4. every file that a component holds for a contract family that it owns

For each such family, openXfactory's manifest SHALL name the component and every folder and checker
in which the component holds the family. The list SHALL include every tracked file they hold. It
SHALL NOT include the component's copy of a shared openXfactory contract or module.

**Files in another repository.** The entry SHALL give the file's path in a complete openXfactory
checkout and the folder where its repository is checked out. For each such repository, the list SHALL
give the folder, the repository's name and the exact commit once. The commit SHALL be the one that
the release commit selects, through openXfactory's own pin and submodule entry or through the
submodule entry of the parent repository. In the second case the list SHALL name the parent, which
marks the commit as derived. These rules SHALL also apply to the files that the earlier rules list
and that openXdox and openDox hold.

**Old copies.** While a moved contract has an identical copy at its old path, its entry SHALL give the
old path as another name, and the copy SHALL have no entry of its own. A file at an old path whose
content differs from the moved file, such as an old checker, SHALL have its own entry.

**Files that may change between releases.** An entry SHALL carry this mark when the earlier rules
would not list its file. A move SHALL NOT add or remove the mark. A file that joins a family after
its move SHALL carry the mark only if every other file of that family does. Marking any other file
SHALL need the owner's recorded approval.

**Older shared copies.** The list SHALL name each copy of a shared contract or module in a selected
component whose content differs from this release's own file, with the release that it came from.

**Checking the list.** The release tool SHALL refuse a list that has a missing, extra or repeated
entry, a wrong digest or mark, or a commit that the release commit does not select. When it cannot
read a listed repository at its commit, it SHALL stop and name the repository and the command that
fetches it. It SHALL NOT report the files as missing or changed.

#### Scenario: A contract is in no manifest entry
- **WHEN** a file is under `contracts/` at the release commit and nobody registered it in the manifest
- **THEN** the release lists it all the same

#### Scenario: A component holds a contract
- **WHEN** a consumer looks up a contract that a component holds
- **THEN** the release gives its path, its digest, the repository and the exact commit
- **AND** the consumer needs no other pin to find and check the file

#### Scenario: A component is reached through another
- **WHEN** a release lists the ring rules that omniGate holds
- **THEN** the omniGate commit comes from the submodule entry of the component that selects omniGate
- **AND** the list names that component as the parent

#### Scenario: The list names a commit that nobody selected
- **WHEN** the list gives a newer commit for a component than the release commit selects
- **THEN** the release tool refuses the list

#### Scenario: A moved contract still has its old copy
- **WHEN** an identical copy of a moved contract is still at its old path
- **THEN** the release has one entry for the contract, which gives both paths

#### Scenario: An old checker differs from the new one
- **WHEN** the checker of a moved family is kept at its old path and its content differs from the component's checker
- **THEN** each checker has its own entry

#### Scenario: A component repository cannot be read
- **WHEN** the release tool cannot read a listed repository at its commit
- **THEN** it stops with a dependency failure that names the repository and how to fetch it
- **AND** it reports none of that repository's files as missing

#### Scenario: Someone marks a strict file
- **WHEN** a change marks a file that the earlier rules list, without the owner's recorded approval
- **THEN** the release tool refuses the list

#### Scenario: An earlier release is checked again
- **WHEN** a release that was published before this requirement is checked
- **THEN** it gives the same result as before

### Requirement: The release tag names the test run of the tested set

This requirement SHALL apply from the first release cut under "A release lists every contract file it
offers". Before the release tag is published, every component commit in the list SHALL be on the
published `main` branch of its repository.

Once a contract family has moved, the release SHALL also have the passing run that
`factory-component-assembly` requires under "openXfactory publishes one tested set". The run SHALL use
the exact release commit. The message of the annotated tag SHALL give the address of the run and, for
each moved family, the component commit and the number of cases that passed. The record belongs in the
tag, because a commit cannot name a run that comes after it.

Before the tag is published, the release check SHALL confirm that the run exists, that it used the
release commit and that it passed. The check of a published tag SHALL refuse a message that has no
run, leaves out a moved family, or gives a family another commit than the list does.

#### Scenario: The run tested another commit
- **WHEN** the run passed on a pull request, and the merge then created a different release commit
- **THEN** the release waits for a passing run on that release commit

#### Scenario: The tag leaves out a family
- **WHEN** a published tag names the run but gives no result for one moved family
- **THEN** the check of the tag fails and names the family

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
paragraph is added. A
file that the inventory marks as one that may change between releases is a second exception, beside
the editorial members. A changed file with that mark SHALL count as an expected state between cuts,
and the next cut SHALL record it. The editorial set stays exactly three. Deleting a listed file SHALL
stay a defect until the next cut, with or without the mark. For a file that another repository holds,
"the blob at that commit" SHALL mean the file at the commit that the checked commit selects through
its pins and submodule entries.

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
- **WHEN** a file that the inventory marks as one that may change between releases differs from its recorded digest
- **THEN** the state is expected and MUST NOT be reported as a defect
- **AND** the next release cut records the new content

#### Scenario: A listed file is deleted between releases
- **WHEN** a commit no longer holds a file that the declared bundle lists
- **THEN** the condition MUST be reportable as a defect, whether or not the file carries the mark

#### Scenario: A new component version is selected between releases
- **WHEN** a merged pull request selects a component version that changes listed files
- **THEN** a changed file with the mark is an expected state, and a changed file without it is a defect until the next release cut
