---
Status: ratified
Ratified: 2026-12-30 by Brett Heap at 7ab8aa040 (review/ratification.md)
Authored: 2026-12-30
Kind: governance
code_surface: openxFactory (scripts/contract_files, scripts/contract_release, their old names in scripts/hermes_runtime_validation, the commands and tests that use them, and the manifest)
target_release: deferred-allocation
sequenced_after: [move-contracts-to-components]
---

# Separate the shared contract tools from the Hermes package

## Why

The Hermes package holds more than Hermes code. It also holds the file reader that the review
council and intent checkers use, the release tool for every contract, and the check of the factories
that openXfactory supports.

The [ratified move rules](../move-contracts-to-components/proposal.md) keep those shared parts in
openXfactory. They also let a component copy a shared file only after openXfactory has registered it
with a digest. Today the shared parts sit inside a family that will leave, and none of the shared
checker code has a digest. This is the first of the four follow-up changes in those rules. **It
moves no contract.**

## What Changes

- **Two folders of their own.** The file reader moves to `scripts/contract_files/`. The release tool
  and the supported factories check move to `scripts/contract_release/`.
- **Old names keep working** until a breaking release that the owner chooses. They return the same
  code, not a second copy, and give a visible warning.
- **The release command can do every release check.** It gains the three that only the Hermes command
  offers today. This change alters no output of an option that exists now.
- **Fifteen shared files are registered** with a digest. The [design](design.md#register-these-files)
  lists them. With them, the checkers of five of the seven families that will move give the same
  output alone as in the full repository.
- **A test runs each family's checkers alone,** so a missing shared file is found before a move.
- **The database tests run again.** Their recorded results store the fingerprint of the file reader,
  so they are out of date as soon as it moves.

## Decided by the owner

**The list of supported factories waits until before the Hermes move.** Brett Heap chose this on
2026-12-30. The rules keep the list in openXfactory, but the file sits in a Hermes folder. This
change separates its check now, leaves the list at its path, and blocks the Hermes move until the
list is separate. The [design](design.md#leave-the-supported-factories-list-for-later) gives the
reasons. This decision does not ratify the change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains the rules for the
  shared tools, the supported factories list and registration.
- [`release-surface-integrity`](specs/release-surface-integrity/spec.md) gains the rule that a
  change to the release tool keeps the results for published releases.

## Impact

- **This must land in a contract release.** It edits files that the current release lists with a
  digest, and the versioning policy treats such an edit as a defect until the next release. The
  release is a normal one, and its number is chosen at the cut.
- **Consumers** change nothing now. The release list grows from 363 files to 369.
- **Editing a registered file** means updating its digest in the manifest in the same pull request.
- **Other open work.** No open pull request edits the code that moves. The draft change
  `adopt-medxsoft-repository-identity` edits the supported factories list and several documents that
  this change also updates, so whichever lands second must be brought up to date.
