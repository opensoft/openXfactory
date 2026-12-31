---
Status: ratified
Ratified: 2026-12-31 by Brett Heap at 121948197 (review/ratification.md)
Authored: 2026-12-31
Kind: governance
code_surface: openxFactory (scripts/verify-factory-components.py, a new scripts/moved_families, a new tests/moved_families, scripts/contract_release, the component workflow, the code owners file, the list of governed paths in AGENTS.md, and the family list in tests/shared_contract_tools)
target_release: deferred-allocation
sequenced_after: [move-contracts-to-components, separate-shared-contract-tools, list-every-contract-in-releases]
---

# Check each contract move from outside

## Why

The [approved move rules](../move-contracts-to-components/proposal.md) let a contract family move to a
component. They say that openXfactory must be able to notice a forgotten file, a changed copy, a
weaker rule and a failing case. The checks that do this do not exist yet, and the rules do not say how
they decide.

Today's checkers cannot do it. Each one tests its own examples and reports only the total:

- **A missing example often goes unnoticed.** Each of the 655 example files of the seven families was
  deleted once, in a copy. For 128 of them, every checker of the family still passed.
- **Some examples are never tested.** In the memory gateway, which is planned as the first move, 49 of
  the 57 listed test cases are only descriptions. Nothing runs them. Nothing reads the content of 11
  of its 23 example files either, beyond checking that they exist.

After a move, the component could edit both the checker and the examples. Its own tests would still
pass.

## What Changes

- **One file list for each move.** It says for every file whether it moves, stays, is shared or only
  mentions the family. The check looks through the family's folders and searches everything else, to
  find files that the list forgot.
- **Copies are compared in every pull request.** Nobody can edit the new copy too early, or an old copy
  alone.
- **One answer for every case.** A small program in openXfactory, the *judge*, gives each case to the
  component's checker and reads the answer. A skipped case fails, and so does one that is refused for
  the wrong reason.
- **A record of every changed rule.** Each new component version comes with a list of the
  requirements, contracts and checker files that changed. The check flags what may be weaker, and only
  the owner can clear a flag.
- **The checks cannot pass by doing nothing.** A missing list or a component that cannot be read is a
  failure.

This change only sets the rules. It moves no file, selects no component version and cuts no release.
The ring rules keep their own checks.

## Decided by the owner

**An example that nothing tests today is listed openly as *not judged*.** Brett Heap chose this on
2026-12-31. Such an example cannot change without the owner's approval, every run names it, and a new
example may not join the list. This decision does not ratify the change.

The approved rules say that every example becomes a case with an expected result. At least 68 have
none: the 49 descriptions and 11 unread files of the memory gateway, and 8 Hermes examples that no
command or test reads. The memory gateway will move with about 18 tested cases and 60 untested ones,
and its move does not have to wait. The gap stays as large as it is today, but everybody can see it.

There were two other choices. One kept the old locations of a family until each such example is tested
or the owner agrees to keep it. The other let no family move until something tests each of its
examples, which means 60 new tests before the memory gateway can move.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains five requirements: the
  file list, the comparison of copies, the answer for each case, the record of changed rules, and
  checks that cannot pass by doing nothing. One approved requirement, "A moved contract is judged from
  outside", gains two exceptions: examples that are not judged, and fixtures whose checker stays here.

## Impact

- **openXfactory** gets a folder with the lists, judges and records of moved families, and the code
  that checks them. The owner reviews every change to them.
- **Component repositories** need no change to their checkers. For two families the judge calls a
  function inside the checker. If the component renames it, the judge changes too, with the owner's
  review.
- **Each selection of a new component version** needs a record, and the owner decides on every flag.
  Since 2026-07-01, 100 changes on `main` touched the rules of these families. About 40 of them would
  have been flagged. One selection usually brings several changes together.
- **The required checks on `main`** change once, before the first move. That needs the owner's approval
  at that time.
- **Consumers** notice nothing.
