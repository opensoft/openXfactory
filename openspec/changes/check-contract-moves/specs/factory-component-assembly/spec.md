## ADDED Requirements

### Requirement: Each move has one checked file list

This requirement and the four that `check-contract-moves` adds with it apply to every contract family
that moves to a component. They do not apply to the ring rules, which follow
`give-omnigate-its-own-triad` only.

openXfactory SHALL keep one **file list** for each family that a proposal wants to move. It SHALL take
over the family's rows in the list that `separate-shared-contract-tools` requires, so that no family
has two lists. It SHALL give the state of the move: *proposed*, *landed*, *finished* when the old
locations are gone, or *reversed*. Each row SHALL name a file and say one of these:

- **It moves.** The row gives the source commit, digest and file mode, and the repository and path it
  moves to.
- **It stays**, with the reason.
- **It is shared.** The manifest registers it as a shared file for this family.
- **It only names the family**, with the reason why it is not part of it.

When a moved file differs from its source, its row SHALL give each restatement as the exact old and new
lines. A contract, a schema or an example SHALL NOT have a restatement.

A check SHALL find the files that need a row in two ways:

1. **By folder.** The check SHALL hold a short list of folders that several families share, such as
   `scripts/`, `contracts/schemas/` and the top of the repository. Any other folder that holds a file
   that moves is a **family folder**, up to the shared folder above it. Every tracked file in it, at
   any depth, SHALL have its own row, whether it is text or not.
2. **By name.** The check SHALL search the path and the text of every other tracked file for the names
   of the family folders and the family's checkers, for its schema identifiers and imports, and for the
   old path of every file that moves. Here one row MAY cover a whole folder when one reason fits every
   file in it, such as change history.

The check SHALL also print each canonical spec, and each file in a shared contract folder, that neither
way found. The proposal for the move SHALL name who read that list.

The check SHALL refuse a file list when a file has no row or two rows, when a row names no file, or when
the state does not fit. The sources file of the release rules SHALL name a family that is landed or
finished, and no other. The manifest SHALL mark a family as relocating while it is landed, and at no
other time.

These searches SHALL run when the file list changes, and so in each pull request that changes the
state. They SHALL NOT refuse other pull requests because they name the family.

#### Scenario: An example was forgotten
- **WHEN** a family's example folder holds a file that has no row, and the file never names the family
- **THEN** the check refuses the list and names the file

#### Scenario: A script was forgotten
- **WHEN** a script in a shared folder imports the family's code and has no row
- **THEN** the check refuses the list and names the script

#### Scenario: Someone writes about the family during the move
- **WHEN** an unrelated pull request adds a document that names the family's folder
- **THEN** that pull request is not refused, and the document needs a row before the move lands

#### Scenario: Something still reads the old path
- **WHEN** a pull request changes the state to finished and a script still reads an old location
- **THEN** the check refuses the pull request and names the script

### Requirement: The copies of a moved family are compared

In every pull request, a check SHALL compare the copies of each family that has a file list, by content
and file mode:

- **Before the move lands, and in the pull request that lands it**, each copy that the selected
  component version holds SHALL equal its source with exactly the listed restatements. In the pull
  request that lands it, that version SHALL hold a copy of every file that moves, and each of those
  files SHALL still equal its source in openXfactory.
- **While the move is landed**, each old contract and example SHALL equal the file in the selected
  component version. Any other old copy of a moved file, such as the checker, SHALL change only in a
  pull request that selects another version, and SHALL have a row in its selection record.
- **When the old locations go**, the pull request SHALL remove only files that moved, or that a later
  selection added at both places.
- **In the pull request that reverses a move**, openXfactory SHALL hold every file that the version
  selected before it holds for the family, including files added since the move. The restatements SHALL
  be turned back, or the file list SHALL give new ones. The component's copy SHALL be gone. The owner's
  approval of the reversal SHALL be the decision for its rows in the selection record.

#### Scenario: A copy has one change too many
- **WHEN** a moved spec carries its listed restatement and one more changed line, and the move has not landed
- **THEN** the check refuses the pull request and shows that line

#### Scenario: A file was never copied
- **WHEN** a pull request lands a move and the component version lacks a test that the list says moves
- **THEN** the check refuses the pull request and names the test

#### Scenario: A fix lands here while the move is proposed
- **WHEN** a fix changes the checker in openXfactory after the component copied it
- **THEN** the move cannot land until the component's copy and the file list have the fix

#### Scenario: Someone edits only the old checker
- **WHEN** a pull request changes the checker at its old path and selects no other component version
- **THEN** the check refuses it and names the file to edit in the component

#### Scenario: The family has grown before the old locations go
- **WHEN** a selected version added an optional field after the move, and the old copy has the same field
- **THEN** the old locations can be removed, although the contract no longer equals its first source

#### Scenario: A reversal forgets a new file
- **WHEN** a contract was added to the family after the move, and the reversal does not bring it back
- **THEN** the check refuses the reversal and names the contract

### Requirement: Every case gets its own answer from the checker

For each family, openXfactory SHALL keep a **judge**: a small program that gives the cases of the
minimum list to the family's checker and reports its answers. It MAY place cases in a folder, start the
checker or call the code that decides. It SHALL NOT decide a case itself. It SHALL start only after the
check that verifies the component selection has passed, and SHALL have no secret and no right to write.

An **example** is any file of the family other than a contract, a spec, code, a test or a README file.
Under `contracts/` and `examples/`, every file in a folder for examples, fixtures or conformance cases
is an example, except a README file. Each one SHALL be an input of a case, or be listed as not judged.
The judge SHALL take every file from the exact commit under test, and SHALL compare its digest with
the minimum list first. A case SHALL pass only when the answer equals the expected result in that
list:

- **An accepted case** is accepted, and a **damaged copy** of it is refused. The list SHALL give the
  damage as one change that breaks a rule of the family, and the reason for the refusal. An empty file
  is not a damaged copy, because a checker may skip it. One change MAY serve several cases.
- **A refused case** is refused for exactly the listed reasons. The reasons SHALL come from what the
  checker reports, not from the reason that the example itself states.

Each case SHALL have exactly one answer. A case that is skipped, repeated, interrupted or not named in
the answer SHALL count as failed. Several cases MAY share one run when the answer names each of them.

The same judge SHALL test the new checker, and the old checker while openXfactory keeps it. Both SHALL
pass every case. A test SHALL show that the judge fails a checker that accepts everything, one that
refuses everything, and one that skips a case.

In a pull request that selects another version, the judge SHALL also give every case to the **earlier
checker**, which is the one selected before. When it gives another answer than the new checker, or no
answer, the case SHALL NOT count as failed for that reason. The difference SHALL be flagged in the
selection record, and the pull request SHALL wait for the owner's decision. For a first selection, the
earlier checker is the old one in openXfactory, which SHALL pass every case.

#### Scenario: A component's checker skips an example
- **WHEN** a component changes its checker to skip one refused example, and the component's own tests pass
- **THEN** the judge gets no answer for that case, and openXfactory refuses the version

#### Scenario: An example is refused for another reason
- **WHEN** a refused case is still refused, but the checker reports a different reason than the list gives
- **THEN** the case fails

#### Scenario: A checker only opens an example
- **WHEN** a checker accepts an example and also accepts its damaged copy
- **THEN** the case fails

#### Scenario: The old checker disagrees
- **WHEN** the old checker in openXfactory and the component's checker give different answers for one case
- **THEN** the check fails and names the case and both answers

#### Scenario: The earlier checker does not know a new entry
- **WHEN** a version adds an entry to a closed list, and only the earlier checker refuses the new case for it
- **THEN** the case has not failed, and the record needs a row with both answers
- **AND** the pull request can merge once the owner's decision is recorded

### Requirement: A selection record lists every changed rule

Each pull request that selects another version of a component that holds a moved family SHALL add one
**selection record** in openXfactory. A check SHALL read the earlier and the new version from the
component pins before and after the pull request, never from the record. It SHALL work out the rows that
the record needs, print them, and refuse a record with a missing, extra or wrong row. There SHALL be
one row for each of these that differs:

- a file in a folder that the sources file names for the family, other than an example or a test
- any other file of the component that the judge saw the checker open, in the earlier or the new
  version, where the judge runs without saved compiled code, so that it sees the source
- an old copy that the pull request changes and that is not identical to the new version
- a case, or the answers that the earlier and the new checker give for it
- an example that is not judged

A row SHALL give the content before and after by digest, or say that there was none. Where the answers
differ, it SHALL give both. It SHALL carry the mark that the owner must approve it, or the reason why it
needs no approval. Each new example SHALL join the minimum list as a case in the same pull request.

The check SHALL **flag** each of these by itself, whatever the row says:

- a requirement or scenario that is gone, or a line of one that was removed or changed
- any change to an existing contract file, other than to a title, description, comment or example in a
  schema
- a case, or an example that is not judged, that was removed or changed
- a case, or the new version's own contracts, for which the earlier checker gives another answer than
  the new one, or no answer

A flagged or marked row SHALL need the owner's recorded decision: approved, or not weaker. It SHALL
name the digests, who decided, when, and where it is recorded, and SHALL count for no other content.
For a first selection, the earlier version is openXfactory's own. The owner's approval of the move
SHALL name the digest of the rows that move, and SHALL be the decision for each file that equals its
source with exactly the listed restatements.

When somebody later finds a weaker rule that was not marked, its row SHALL be changed to **waiting**, or
added as waiting when the record has none for that file. The owner's decision closes it: approved, not
weaker, or undone by a later version. A later version that restores the earlier content also closes it,
and the check SHALL compare the digests. The release tool SHALL refuse a release while any row waits.
No other change to an earlier record SHALL be accepted.

#### Scenario: A changed schema is missing from the record
- **WHEN** a component version changes a schema and the selection record has no row for it
- **THEN** the check refuses the record and names the schema

#### Scenario: A rule moves into a new helper file
- **WHEN** a component moves a checker rule into a new file outside the family's folders
- **THEN** the judge sees the checker open that file, and the record needs a row for it

#### Scenario: A removed requirement is called harmless
- **WHEN** a record says that a removed requirement needs no approval
- **THEN** the check flags the row, and the selection waits for the owner's decision

#### Scenario: The content changes after the approval
- **WHEN** the owner approved a change and the component then edits the same file again
- **THEN** the approval does not cover the new content

#### Scenario: A weaker rule is found and undone
- **WHEN** a merged selection loosened a rule without a mark, and a later version restores the earlier content
- **THEN** releases wait from the moment the row is changed until that later version is selected

### Requirement: The move checks cannot pass by doing nothing

Before the first move lands, the checks in this specification SHALL run in every pull request, as part
of the check that verifies component selections. They SHALL also run on the exact commit of a release.
Only the two searches for the file list are left out where the list does not change. For a release, the
judge SHALL run a second time with the release's own shared contracts in place of the components'
copies. Both runs SHALL pass before the release is published.

The checks SHALL cover each family that the sources file, the manifest's relocating marks or a file list
names, before or after the pull request. For such a family each of these SHALL be a failure:

- its file list is missing, unless the pull request removes it as allowed below
- the move has landed, and its minimum list, its judge or the record of a selection is missing
- a component that holds it cannot be read at its commit, in which case the failure SHALL name the
  component and the command that fetches it

A file list SHALL be removed only when the move was never landed and the component's copy is gone, or
when the move was reversed.

For each family, the run SHALL print the component commit, the number of cases, the number that passed,
and the number and names of the examples that are not judged. The release tag SHALL take its numbers
from the first run on the release commit.

The code owners file SHALL name the owner for the file lists, the minimum lists, the judges, the
selection records and the code of these checks.

#### Scenario: A submodule was not fetched
- **WHEN** the run cannot read a component that holds a moved family
- **THEN** it fails and names the component, and it does not report the family as passed

#### Scenario: Someone takes a family out of the sources file
- **WHEN** a pull request removes a landed family from the sources file and leaves everything else in place
- **THEN** the check fails, because the file list and the manifest still name the family

#### Scenario: No family has moved yet
- **WHEN** nothing names a moved family
- **THEN** the run says so and passes, and the tests of the checks themselves still run

## MODIFIED Requirements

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

**Modified over `move-contracts-to-components`'s addition by check-contract-moves (2026-12-31):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds two exceptions. An example or fixture is judged when a checker or a test works out its expected result: it is accepted and a damaged copy of it is refused, or it is refused and the checker reports the reason. One that nothing in openXfactory judged before the move SHALL be in the minimum list as **not judged**, with its digest and the reason. The proposal for the move SHALL name each one, so that the owner approves them with the move. Changing or removing it SHALL need the owner's approval, like a change to a case. It MAY become a case later. A case SHALL NOT become not judged, and an example that is added after the move SHALL be a case. A fixture whose checker stays in openXfactory SHALL be in the minimum list with the name of that checker, which SHALL keep running it there. Neither kind SHALL count as a case.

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

#### Scenario: An example was never judged
- **WHEN** a family moves with an example that nothing in openXfactory ever judged
- **THEN** the minimum list names it as not judged, and the number of passed cases leaves it out
- **AND** nobody may change or remove it without the owner's approval

#### Scenario: Someone stops judging a case
- **WHEN** a pull request changes a case into an example that is not judged
- **THEN** the check refuses the change

#### Scenario: A fixture belongs to a checker that stays
- **WHEN** a family's list of fixtures names one that a checker staying in openXfactory runs
- **THEN** that checker keeps running it, and the component's checker is not asked about it
