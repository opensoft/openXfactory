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
- **Today's rules refuse a submodule** as a source of digests, so a component's file cannot be listed.

## Goals / Non-Goals

Let one openXfactory release list every shared contract file, wherever it is held. This change moves
no file, selects no component version, cuts no release and reserves no version number.

## Decisions

### Take whole folders, not a list of groups

Everything under `contracts/` is listed. So are the files that the manifest registers elsewhere, such
as checkers, and everything listed today. Nobody has to remember to add a new group.

For a family in a component, openXfactory's manifest names the folders and checkers that hold it. The
list then takes every file they hold. The component cannot shorten the list by editing its own
manifest.

### Add optional fields to the existing list

| Where | Field | Meaning |
| --- | --- | --- |
| Top | `components` | One row for each other repository: `folder`, `repository`, `commit`. A repository reached through another also has `selected_through`. |
| Top | `older_copies` | Each copy in a component that differs from this release's shared file: `component`, `copy`, `shared_file`, `digest`, `from_release` |
| Entry | `component` | The folder of the repository that holds the file |
| Entry | `other_names` | Old paths that still hold an identical copy |
| Entry | `may_change_between_releases` | Present only on files that today's rules do not list |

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

The entry keeps its type, mode, digest and schema fields. The path works in a complete openXfactory
checkout. A consumer without submodules removes the folder name and reads the rest from the
repository at that commit.

Two limits also change. File IDs may have 256 characters, because 12 file names already need more than
128. The list of types gains the ones that the manifest already uses, such as `registry` and `policy`.

The schema version stays 1. The versioning policy counts new optional fields as a compatible change,
and the first release under these rules can then be a normal one. The new rules start at that
release, and the tool records its number at the cut, as it did for earlier groups.

### Derive commits, never choose them

openXfactory pins only the components it selects directly. For any other repository, the tool follows
the submodule entries from the release commit: for example `openXmuscle`, then `openXfoundry`, then
`omniGate`. The list records the result. A list that names any other commit is refused.

### Keep one strictness for each file

| File | A change between releases |
| --- | --- |
| The changelog, the manifest and `contracts/README.md` | Expected, as today |
| Any other file that today's rules list | An error until the next release, as today |
| A newly listed file | A note, and the next release records it |
| Any listed file that is deleted | An error until the next release |

A move does not change a file's row. The Hermes and intent files stay strict in openXmind, so a new
component version that changes them needs a release, as a change to them does today.

A deleted file is always an error because removing a contract can break a consumer. In the 24 releases
measured, only one merge deleted contract files that were not listed: the split of openDox.

One more check covers a cut that forgets to update the declared version. Today that shows up as an
error on a strictly listed file. If only newly listed files changed, it would be a note. So the
nightly check also refuses a list that is newer than the declared version. No published release breaks
this rule.

### Put the test record in the tag

The final test run uses the exact release commit, so that commit cannot name the run. The annotated
tag is written afterwards and does not expire, unlike test logs. Its message gives the address of the
run and, for each moved family, the component commit and the number of cases passed. No record is
needed until a family has moved.

### Change these parts of the policy

`docs/contract-versioning-policy.md` changes in the same release:

| Section | Change |
| --- | --- |
| Version Identity | The digests include component files, at the commits that the release commit selects. The release is still identified by the same five values. |
| Release Digest Inventory | Replace the list of groups with the new membership rule. Allow a component's file at a selected commit. Working copies, branches and symlinks stay invalid. The list still never gives openXfactory's own commit. |
| What a red `verify-commit` at HEAD means | Add the table above. A published release must still match exactly. |
| Bundle Realization Order | Step 3 runs the minimum lists of moved families. Step 5 puts the record in the tag, after checking that every component commit is on its published `main`. |
| Domain Upgrade Runbook | A consumer takes component commits from the release and does not choose them. |

## Evidence

- A sample complete list for `contract-v4.9`, with the five repositories and four files above, passes
  a draft of the extended schema.
- All 63 lists that a published tag holds give the same schema result before and after the extension.
- Every component commit selected today is on the published `main` branch of its repository.
- No open change edits the five requirements that this one modifies.

## Risks / Trade-offs

- **A slower check, unless reading improves.** Checking 363 files takes about 17 seconds, because each
  file is read on its own. Reading all 1,774 in one batch took under a second, so the build must do
  that.
- **The four files change path in the list.** The old paths have led nowhere since `contract-v4.0`.
  The changelog will give the old and new paths.
- **A note is easier to miss than an error.** Newly listed files are not checked at all today, so this
  is still stricter than now.
- **Publishing depends on other repositories.** If a component repository is unavailable, a release
  cannot be checked. The tool must say so, and must not report its files as missing.

## Alternatives

- **List only registered files.** This keeps the list shorter. But at `contract-v4.9`, 1,210 files
  under `contracts/` are neither registered nor listed, including all 360 council files. They would
  stay invisible.
- **Publish a second list beside the current one.** Old tools would see no change. But each release
  would have two lists to keep equal, and the four wrong paths would stay.
- **Start version 2 of the list.** The policy treats a new schema version as a breaking release, and
  that is not needed for optional fields.
