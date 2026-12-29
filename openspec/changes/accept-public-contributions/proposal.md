---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory (.github/workflows/, CONTRIBUTING.md and the repository's Actions settings)
target_release: implemented (repository rules and settings, no contract release)
---

# Accept contributions from anyone, reviewed before they are tested

## Why

openXfactory is public, so anyone can fork it and open a pull request. No rule says what
happens next. Two gaps matter:

- **Order.** Testing a pull request runs its code. Nothing requires a review before that.
- **Required tests.** At least one required check needs a stored key. GitHub gives no stored
  keys to a pull request from a fork, so that check
  [is expected to fail](design.md#what-happens-today) however good the change is.

## What Changes

- **Accept a pull request from anyone.** No account verification is needed.
- **Review first, test second.** Formen read the change before any of its code runs.
- **Test one exact commit, without keys.** A new commit needs a new review and new tests.
- **Make required checks passable without a stored key,** with nothing quietly skipped.
- **Name the protected changes** that a person must look at before testing as well as before
  merging.
- **Keep the owner's yes for every merge.** Formen recommend. Nothing merges by itself.
- **Record how often Formen and the owner agree.** That evidence decides whether any merge
  can become automatic later.

## Capabilities

### New Capabilities

- [`public-contribution-intake`](specs/public-contribution-intake/spec.md) covers an outside
  pull request from arrival to the owner's decision.

### Modified Capabilities

None. The ratified
[review lane](../add-substantive-review-lane/specs/roles-authority-model/spec.md) keeps
deciding who reviews and what may ever be approved without a person.

## Impact

- **Contributors** get a `CONTRIBUTING.md` that says what to expect.
- **Workflows** need a change to each required check that uses a stored key.
- **Repository settings** must hold test runs from every outside contributor. An
  administrator makes that change.
- **The owner** approves each merge and releases tests by hand at first.
- **Pull requests from people with write access** work as they do now.

## Out of scope

- Merging anything automatically. That needs its own change.
- Verified contributors, signed contributions and identity levels.
- Running outside code on the organization's own machines.
- Other public repositories. Each one adopts these rules by its own change.
