## ADDED Requirements

### Requirement: Each move has one checked file list

openXfactory SHALL keep one **file list** for each family that a proposal wants to move. It SHALL take
over the family's rows in the list that `separate-shared-contract-tools` requires, so that no family
has two lists. Each row SHALL name a file and say one of these:

- **It moves.** The row gives the source commit, digest and file mode, and the repository and path it
  moves to.
- **It stays**, with the reason.
- **It is shared.** The manifest registers it as a shared file for this family.
- **It only names the family**, with the reason why it is not part of it.

One row MAY cover a whole folder when one reason fits every file in it, such as change history. A file
that moves SHALL have its own row. When a moved file differs from its source, its row SHALL give each
restatement as the exact old and new lines.

A check SHALL search every tracked text file for the family's folder names, schema identifiers and
imports, and for the old path of every file that moves. It SHALL refuse the list when:

- a file that the search finds has no row
- a row names no file, or two rows name the same file
- the file at the new home is not its source with exactly the listed restatements
- the list and the sources file of the release rules disagree about what the family holds

The check SHALL run when the list changes, in the pull request that lands the move, and in the one
that removes the old locations. It SHALL NOT refuse other pull requests because they name the family.

#### Scenario: A file was forgotten
- **WHEN** a script imports the family's code and the list has no row for that script
- **THEN** the check refuses the list and names the script

#### Scenario: A copy has one change too many
- **WHEN** a moved spec carries its listed restatement and one more changed line
- **THEN** the check refuses the move and shows that line

#### Scenario: Someone writes about the family during the move
- **WHEN** an unrelated pull request adds a document that names the family's folder
- **THEN** that pull request is not refused, and the document needs a row before the move lands

#### Scenario: Something still reads the old path
- **WHEN** a pull request removes a family's old locations and a script still reads one of them
- **THEN** the check refuses the pull request and names the script

### Requirement: Every case gets its own answer from the checker

For each family, openXfactory SHALL keep a **judge**: a small program that gives one case of the minimum
list to the family's checker and reports the checker's answer. It MAY place the case in a folder,
start the checker or call the code that decides, and read the answer. It SHALL NOT hold a rule of the
family. The owner SHALL approve each change to it. It SHALL start only after the check that verifies
the component selection has passed, and SHALL have no secret and no right to write.

A case MAY have several input files. Every example file of the family SHALL be an input of a case, or
be listed as not judged. The judge SHALL take each case from the exact commit under test and SHALL
compare its digests with the minimum list first. A case SHALL pass only when the answer equals the
expected result in that list:

- **An accepted case** is accepted, and a damaged copy of it is not. The damaged copy shows that the
  checker reads the file.
- **A refused case** is refused for exactly the listed reasons. The reasons SHALL come from what the
  checker reports, not from the reason that the example itself states.

Each case SHALL have exactly one answer. A case that is skipped, repeated, interrupted or not named in
the answer SHALL count as failed. Several cases MAY share one run when the answer names each of them.

The same judge SHALL test the new checker, the checker selected before it, and the old checker while it
is kept. A test SHALL show that the judge fails a checker that accepts everything, one that refuses
everything, and one that skips a case.

#### Scenario: A component's checker skips an example
- **WHEN** a component changes its checker to skip one refused example, and the component's own tests pass
- **THEN** the judge gets no answer for that case, and openXfactory refuses the version

#### Scenario: An example is refused for another reason
- **WHEN** a refused case is still refused, but the checker reports a different reason than the list gives
- **THEN** the case fails

#### Scenario: A checker no longer reads an example
- **WHEN** a checker accepts an example and also accepts a damaged copy of it
- **THEN** the case fails

#### Scenario: The old checker disagrees
- **WHEN** the old checker and the component's checker give different answers for one case
- **THEN** the check fails and names the case and both answers

### Requirement: A selection record lists every changed rule file

Each pull request that selects another version of a component that holds a moved family SHALL add one
**selection record** in openXfactory. It SHALL give the earlier and the new commit, and one row for each
file that differs and holds the family's requirements, schemas or checkers. The checkers include every
file of the component that they import or read to reach an answer. A row SHALL give the digests before
and after, and either the mark that the owner must approve it or the reason why it needs no approval.
For a first selection, the earlier version is openXfactory's own, and the owner's approval of the move
SHALL cover the restatements in its file list.

A check SHALL work out the differences from the two commits and SHALL refuse a record with a missing,
extra or wrong row. It SHALL also **flag** each of these by itself:

- a requirement or scenario that is gone, or a line of one that was removed or changed
- any change to a schema, other than to a title, description, comment or example
- a case that was removed or changed
- a case or a contract on which the earlier and the new checker disagree

A flagged row SHALL need the owner's recorded decision: approved, or not weaker. Nobody else SHALL
clear a flag. A decision SHALL name the row's digests, who decided, when, and where it is recorded. It
SHALL count for no other content.

When somebody later finds a weaker rule that was not marked, a row SHALL be added to the record as
**waiting**. The release tool SHALL NOT publish a release while any row waits for the owner.

#### Scenario: A changed schema is missing from the record
- **WHEN** a component version changes a schema and the selection record has no row for it
- **THEN** the check refuses the record and names the schema

#### Scenario: A removed requirement is called harmless
- **WHEN** a record says that a removed requirement needs no approval
- **THEN** the check flags the row, and the selection waits for the owner's decision

#### Scenario: The content changes after the approval
- **WHEN** the owner approved a change and the component then edits the same file again
- **THEN** the approval does not cover the new content

#### Scenario: A weaker rule is found after the merge
- **WHEN** a merged selection turns out to have loosened a rule without a mark
- **THEN** a waiting row is added, and no release is published until the owner decides or the change is undone

### Requirement: The move checks cannot pass by doing nothing

Before the first move lands, the checks in this specification SHALL run in every pull request, as part
of the check that verifies component selections. They SHALL also run on the exact commit of a release.
For every family that the sources file names, a missing file list, minimum list, judge or selection
record SHALL be a failure. So SHALL a component that cannot be read at its commit. That failure SHALL
name the component and the command that fetches it.

For each family, the run SHALL print the component commit, the number of cases, the number that
passed, and the examples that are not judged. The release tag SHALL take its numbers from that run.

The code owners file SHALL name the owner for the file lists, the minimum lists, the judges, the
selection records and the code of these checks.

#### Scenario: A submodule was not fetched
- **WHEN** the run cannot read a component that holds a moved family
- **THEN** it fails and names the component, and it does not report the family as passed

#### Scenario: A pull request deletes a minimum list
- **WHEN** a pull request removes the minimum list of a moved family
- **THEN** the check fails, and the change also needs the owner's review

#### Scenario: No family has moved yet
- **WHEN** the sources file names no family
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

**Modified over `move-contracts-to-components`'s addition by check-contract-moves (2026-12-31):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds one exception. An example or fixture that no checker and no test in openXfactory judged before the move SHALL be in the minimum list as **not judged**, with its digest and the reason. It SHALL NOT count as a case. The proposal for the move SHALL name each one, so that the owner approves them with the move. Changing or removing it SHALL need the owner's approval, like a change to a case. It MAY become a case later. A case SHALL NOT become not judged, and an example that is added after the move SHALL be a case.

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
