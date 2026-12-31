---
Status: ratified
Ratified: 2026-12-30 by Brett Heap at f2efdea18 (review/ratification.md)
Authored: 2026-12-30
Kind: governance
code_surface: openxFactory (scripts/contract_release, scripts/doc_health/release_inventory.py, the release inventory schema, a new contracts/release-sources.yaml, the code owners file, the manifest, the versioning policy, and their tests)
target_release: deferred-allocation
sequenced_after: [move-contracts-to-components, separate-shared-contract-tools]
---

# List every contract in a release

## Why

Each openXfactory release comes with a list of files and their digests, so that a consumer can check
what it received. That list has two gaps:

- **It leaves out most contracts.** `contract-v4.9` holds 1,638 files under `contracts/` and lists 251
  of them. None of the council, memory gateway, avatar or Omnigent files are listed.
- **It cannot name another repository.** Since `contract-v4.0`, every list gives four files at paths
  that no longer exist in openXfactory. They moved to openXdox and openDox, and the list does not say
  so.

The [ratified move rules](../move-contracts-to-components/proposal.md) let a contract family move to
a component only after the release rules cover both. This is the second of the four follow-up changes
in those rules. **It moves no contract and cuts no release.**

## What Changes

- **A release lists every contract file.** That is everything under `contracts/`, every file that the
  manifest registers elsewhere, and every file listed today.
- **A release can list a file that a component holds.** The entry gives the file's path, and the list
  gives the repository and the exact commit. A consumer still pins one openXfactory release and
  nothing else.
- **An old copy is a second name, not a second contract.** While a moved contract still has a copy at
  its old path, one entry gives both paths. If the copies differ, the release stops.
- **Newly listed files may change between releases.** The nightly check notes such a change, and the
  next release records it. Files that are listed today keep their strict rule, and so do new files in
  the same groups. Loosening one needs the owner's approval.
- **Nothing leaves a release quietly.** A release that drops a path must name it in the changelog.
- **The release tag names the test run.** Once a family has moved, the tag says which run tested the
  release and how many cases passed for each family.
- **Published releases keep their results.** The new fields in the list are optional, so every
  existing list stays valid.

The [design](design.md) shows the new list and the exact policy changes.

## Decided by the owner

**A change to a newly listed file between two releases is only noted.** Brett Heap chose this on
2026-12-30. The nightly check mentions the change, the next release records it, and nobody has to act.
Files that are listed today keep their strict rule. This decision does not ratify the change.

The other choice was a release for every such change. Since `contract-v2.0` there were 23 releases. In
that time 99 other changes on `main` edited contract files that no release listed, and no strictly
listed file. Each of them would have needed its own release.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`release-surface-integrity`](specs/release-surface-integrity/spec.md) gains five requirements: what
  a release lists, which files are strict, where a file is held, what the release tool refuses, and
  what the release tag says. Its rule on changes between releases covers the new files.
- [`hermes-governed-record-integrity`](specs/hermes-governed-record-integrity/spec.md): the release
  list may hold files from a component at an exact commit.
- [`shared-contract-ownership`](specs/shared-contract-ownership/spec.md): a consumer finds those files
  through its one openXfactory pin.
- [`doc-health`](specs/doc-health/spec.md): the nightly check reports a change to a newly listed file
  as a note.
- [`neutral-product-pin`](specs/neutral-product-pin/spec.md): registering a file does not need its own
  release when that file may change between releases.

The move rules name the first three. The last two must change with them. Otherwise the nightly check
would report every contract change as an error, and every new contract file would need a release.

## Impact

- **Consumers** change nothing for the releases they pin today. A tool that reads the list may need an
  update when its owner upgrades:
  - A tool that refuses unknown fields must accept the new ones.
  - A tool that looks up a file by path must also search the other names.
  - A tool that reads every listed file must read a component's files from the listed repository.
- **The list grows** from 363 entries to about 1,790, and from about 100 KB to about 600 KB.
- **This must land in a contract release,** because it edits the policy and other strictly listed
  files. [PR #1430](https://github.com/opensoft/openXfactory/pull/1430) waits for a release too, so
  one release could carry both. The owner decides that at the cut.
- **What still blocks the first move:** protection for the component repositories, the checks here
  that can stop a merge, and approval of the trial.
