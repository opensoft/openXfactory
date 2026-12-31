# Review and handoff

## 1. Review

- [ ] 1.1 Get the owner's [decision](proposal.md#decision-for-the-owner) on examples that nothing tests today.
- [ ] 1.2 Validate the packet with the pinned OpenSpec tool. When a pull request exists, add the `README.md` record and generate the sequencing ledger row with its real number.
- [ ] 1.3 Record the owner's decision on the exact revision. Then tick task 2.3 of `move-contracts-to-components`. Change no code before then.

## 2. Build

A Speckit feature owns the detailed tasks. It starts from the tools in
`separate-shared-contract-tools`, and is done when all of these are true:

- [ ] 2.1 The shared code reads a file list, a minimum list and a selection record, and refuses each wrong one that the [rules](specs/factory-component-assembly/spec.md) name. Small sample repositories cover each refusal.
- [ ] 2.2 The search finds every file that a trial list for the memory gateway leaves out. The file list and the list in `tests/shared_contract_tools` hold each family once.
- [ ] 2.3 A judge for the memory gateway gives one answer for each of its cases at today's commit, with openXfactory as its home. The tests show that it fails a checker that accepts everything, one that refuses everything and one that skips a case.
- [ ] 2.4 The comparison of old and new copies, and of old and new checkers, works on a sample family that has moved.
- [ ] 2.5 The check flags each kind of change that the rules name, and refuses a record that clears a flag without the owner's decision.
- [ ] 2.6 The release tool refuses a release while a row waits for the owner, and takes the numbers for the tag from the run on the release commit.
- [ ] 2.7 The component workflow runs the checks within its time limit, and the code owners file names the new folders and `tests/omnigate_releases/`.

The judges of the other families are built with the proposals that move them.

## 3. Before the first move

- [ ] 3.1 Get the owner's approval to make `factory-components` a required check on `main`, then make it one.
- [ ] 3.2 Show in a trial pull request that a wrong list stops the merge.
