# Design: list every contract in a release

## Context

I measured the current list on `main` and on the published releases on 2026-12-30.

| At `contract-v4.9` | Files |
| --- | --- |
| Entries in the release list | 363 |
| Files under `contracts/`, without the lists themselves | 1,638 |
| Of those, listed | 251 |
| Entries in a complete list | 1,774 |

- **Each group was added by hand.** The list covers the Hermes contracts, and later releases added the
  intent, clearing and private connectivity groups one at a time in code. A new group is left out
  until someone notices.
- **Consumers already work around the gaps.** One install repository records that the list "can NOT be
  used" for the identity contracts, and takes its digests from the manifest instead.
- **Four entries point at nothing.** Their files are in `openXdox/spec`, `openXdox/code` and
  `openDox/spec`. The release tool knows where to look, but the list does not tell a consumer.
- **The policy refuses a submodule** as a source of digests. The release tool already reads those four
  files from submodules, but the list has no way to say so.

## Goals / Non-Goals

Let one openXfactory release list every shared contract file, wherever it is held. This change moves
no file, selects no component version, cuts no release and reserves no version number.

## Decisions

### Take whole folders, not a list of groups

Everything under `contracts/` is listed. So are the files that the manifest registers elsewhere, such
as checkers, and everything listed today. Nobody has to remember to add a new group.

For a family in a component, a new file in openXfactory, `contracts/release-sources.yaml`, names the
folders and checkers that hold it. The list then takes every file they hold. The component cannot
shorten the list by editing its own files. The owner reviews every change to the sources file, because
the code owners file names it. The manifest has no such protection today.

### Add optional fields to the existing list

| Where | Field | Meaning |
| --- | --- | --- |
| Top | `components` | One row for each other repository: `folder`, `repository`, `commit`. A repository reached through another also has `selected_through`. |
| Top | `older_copies` | Each copy in a component that differs from this release's shared file: `component`, `copy`, `shared_file`, `digest`, `from_release` |
| Entry | `component` | The folder of the repository that holds the file |
| Entry | `other_names` | Old paths that still hold the same content |
| Entry | `may_change_between_releases` | The mark. A strict file does not have it. |

This is how one of the four misplaced files would look:

```yaml
components:
  - folder: openXdox
    repository: opensoft/openXdox
    commit: 9564d5d9462ffd1a3155d9177206368e5061efa8
  - folder: openXdox/spec
    repository: opensoft/openXdox-spec
    commit: f088b09732e236279898b53ab9fb0f5ebc89509a
    selected_through: openXdox
entries:
  - artifact_id: gate-action-record
    path: openXdox/spec/contracts/schemas/gate-action-record.schema.yaml
    component: openXdox/spec
```

The entry keeps its ID, type, mode, digest and schema fields. The path works in an openXfactory
checkout with every submodule. A consumer without submodules removes the folder name and reads the
rest from the repository at that commit.

Two limits also change:

- **IDs** may have 256 characters, because 12 file names already need more than 128. The pattern in
  the schema repeats the old limit, so it changes too.
- **Types** stay the same for files that are listed today. A new entry takes its type from the file's
  manifest entry, or from its name when it has none. The list of types gains the ones that only the
  manifest uses, such as `registry` and `policy`. Where both use the same word, such as
  `fixture_index`, the list keeps its own spelling.

The schema version stays 1. The versioning policy counts new optional fields as a compatible change,
so the first release under these rules can be a minor one. A tool that carries an older copy of the
schema will refuse a new list until it takes the new copy, and the changelog will say so.

The new rules start with the release that they land in. The release tool records that release's number
at the cut, as it did for earlier groups.

### Derive commits, never choose them

openXfactory pins only the components it selects directly. For any other repository, the tool follows
the submodule entries and pins from the release commit: for example `openXmuscle`, then
`openXfoundry`, then `omniGate`. The list records the result. A list that names any other commit is
refused. Before the release commit exists, the tool uses the staged submodule entries.

### Keep one strictness for each file

| File | A change between releases |
| --- | --- |
| The changelog, the manifest and `contracts/README.md` | Expected, as today |
| Strict: any other file that today's rules list | An error until the next release, as today |
| Marked: a newly listed file | A note, and the next release records it |
| Any listed file that is deleted | An error until the next release |

A move does not change a file's row. The sources file records each approved change from one row to
another, because a tool cannot read an approval from a pull request. The Hermes and intent files stay strict in openXmind, so a new
component version that changes them needs a release, as a change to them does today.

A deleted file is always an error because removing a contract can break a consumer. Since
`contract-v2.0`, only one change on `main` deleted contract files that were not listed: the split of
openDox.

One more check covers a cut that forgets to update the declared version. Today that shows up as an
error on a strict file. If only marked files changed, it would be a note. So the nightly check also
reports an error when the repository holds a list for a later version than the manifest declares. No
published release breaks this rule. Two past commits on `main` did, and both were this mistake.

This follows the constitution. Each cut still commits the manifest, the changelog and every digest
together. The policy already asks the changelog to name every changed contract, and that includes
marked files.

### Put the test record in the tag

The tests run after the release commit exists, so the commit cannot contain a link to them. The tag is
written afterwards, and it does not expire as test logs do. No record is needed until a family has
moved. The message ends with lines that a tool can read:

```text
Tested-run: <address of the run>
Tested-family: <family> <component folder> <commit> <passed>/<cases>
Tested-ring-rules: <address of the passing result>
```

The commit is the one that the list gives for the component's own folder, such as
`components/openXmesh`. That commit selects the component's other repositories.

A published tag is never changed, so `verify-promotion` checks these lines before the tag is pushed,
and `verify-tag` checks them again afterwards. The checks proposed in task 2.3 of the move rules will
say whether a weaker rule still waits for approval.

### Change these parts of the policy

`docs/contract-versioning-policy.md` changes in the same release:

| Section | Change |
| --- | --- |
| Version Identity | The digests include component files, at the commits that the release commit selects. The release is still identified by the same five values. |
| Release Digest Inventory | Replace the list of groups with the new membership rule. Allow a component's file at a selected commit. Working copies, branches and symlinks stay invalid. The list leaves out every release list, not only itself, and still never gives openXfactory's own commit. |
| What a red `verify-commit` at HEAD means | Add the table above. A published release must still match exactly. |
| Bundle Realization Order | Step 2 names every dropped path in the release's own changelog entry. An old name goes only in a breaking release. Step 3 runs the minimum lists of moved families and confirms that no weaker rule waits for approval. Step 5 puts the record in the tag, after checking that every component commit is on its published `main`. |
| Domain Upgrade Runbook | A consumer takes component commits from the release and does not choose them. Its tools must handle the new fields, other names and files in another repository. |

## Evidence

- A sample complete list for `contract-v4.9`, with the five repositories and four files above, passes
  a draft of the extended schema.
- All 63 lists that a published tag holds give the same result under today's schema and that draft. The
  final schema is written in the build.
- Every component commit selected today is on the published `main` branch of its repository.
- No open change edits the five requirements that this one modifies.

## Risks / Trade-offs

- **The current rules expect the Hermes and intent files at their old paths** and stop without them. The
  breaking release that removes those paths must remove that expectation too.
- **A slower check, unless reading improves.** Checking 363 files takes 10 to 17 seconds, because each
  file is read on its own. Reading all 1,774 in one batch took under a second, so the build must do
  that.
- **The nightly check needs the component repositories.** Without them it can only say which files it
  did not check, so its checkout must include them.
- **The four files change path in the list.** The old paths have led nowhere since `contract-v4.0`.
  The changelog will give the old and new paths.
- **A note is easier to miss than an error.** Newly listed files are not checked at all today, so this
  is still stricter than now.
- **A listed repository must stay readable.** If one is deleted or made private, the releases that name
  it can no longer be checked.
- **Publishing depends on other repositories.** If a component repository is unavailable, a release
  cannot be checked. The tool must say so, and must not report its files as missing.

## Alternatives

- **List only registered files.** This keeps the list shorter. But at `contract-v4.9`, 1,210 files
  under `contracts/` are neither listed nor registered, even as part of a folder. All 360 council files
  are among them. They would stay invisible.
- **Publish a second list beside the current one.** Old tools would see no change. But each release
  would have two lists to keep equal, and the four wrong paths would stay.
- **Start version 2 of the list.** The policy treats a new schema version as a breaking release, and
  that is not needed for optional fields.
