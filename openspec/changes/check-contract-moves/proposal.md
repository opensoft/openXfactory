---
Status: draft
Authored: 2026-12-31
Kind: governance
code_surface: openxFactory (scripts/verify-factory-components.py, a new scripts/moved_families, a new tests/moved_families, the component workflow, the code owners file, and the family list in tests/shared_contract_tools)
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
  mentions the family. A search finds the files that the list forgot.
- **One answer for every case.** A small program in openXfactory, the *judge*, gives each case to the
  component's checker and reads the answer. A skipped case fails, and so does one that is refused for
  the wrong reason.
- **A record of every changed rule.** Each new component version comes with a list of the
  requirements, schemas and checker files that changed. The check flags what may be weaker, and only
  the owner can clear a flag.
- **The checks can stop a merge, and cannot pass by doing nothing.** A missing list or a component that
  cannot be read is a failure.

This change only sets the rules. It moves no file, selects no component version and cuts no release.

## Decision for the owner

**What should happen with examples that nothing tests today?** The approved rules say that every
example becomes a case with an expected result. For at least 68 examples nobody can say what the
checker answers, because it never reads them.

- **List them openly as *not judged* (recommended, and written into this draft).** They are protected
  against changes, the test run shows them apart from the passed cases, and a new example may not join
  them. The first move does not have to wait. The gap stays as large as it is today, but it becomes
  visible.
- **Make them real tests first.** No family moves until something tests each of its examples. That
  closes the gap, but the memory gateway needs 60 new tests before it can move.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains four requirements: the
  file list, the answer for each case, the record of changed rules, and checks that cannot pass by
  doing nothing. One approved requirement, "A moved contract is judged from outside", gains the
  exception for examples that are not judged.

## Impact

- **openXfactory** gets a folder with the lists, judges and records of moved families, and the code
  that checks them. The owner reviews every change to them.
- **Component repositories** need nothing new. Their checkers do not have to change.
- **Each selection of a new component version** needs a record, and the owner decides on every flag.
  Since 2026-07-01, 102 changes on `main` touched the rules of these families. In 22 of them an
  existing schema changed, or a line of a requirement was removed or changed.
- **The required checks on `main`** change once, before the first move. That needs the owner's approval
  at that time.
- **Consumers** notice nothing.
