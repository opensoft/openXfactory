# Review and handoff

## 1. Review

- [x] 1.1 Get the owner's [decision](proposal.md#decided-by-the-owner) on examples that nothing tests
      today.
- [x] 1.2 Validate the packet with the pinned OpenSpec tool. When a pull request exists, add the
      `README.md` record and generate the sequencing ledger row with its real number.
- [x] 1.3 Record the [owner's decision](review/ratification.md) on the exact revision. Then tick task 2.3 of
      `move-contracts-to-components`. Change no code before then.

## 2. Build

A Speckit feature owns the detailed tasks. It starts from the tools in
`separate-shared-contract-tools`, which must be on `main` first. It is done when all of these are true:

- [ ] 2.1 The shared code reads a file list, a minimum list and a selection record, and refuses each
      wrong one that the [rules](specs/factory-component-assembly/spec.md) name. Small sample
      repositories cover each refusal and each state of a move.
- [ ] 2.2 For a trial list of the memory gateway, leaving out any one file is noticed. Each family is in
      only one of `tests/shared_contract_tools` and the new folder.
- [ ] 2.3 The comparison of copies works on a sample family that is proposed, landed, finished and
      reversed.
- [ ] 2.4 A judge for the memory gateway gives one answer for each of its cases at today's commit, with
      openXfactory as its home. The tests show that it fails a checker that accepts everything, one
      that refuses everything and one that skips a case.
- [ ] 2.5 The check prints the rows that a selection needs and flags each kind of change that the rules
      name. It refuses a record that clears a flag without the owner's decision.
- [ ] 2.6 The release tool refuses a release while a row waits for the owner, and takes the numbers for
      the tag from the run on the release commit. The comparison with published releases that
      `separate-shared-contract-tools` requires is on record, and the change lands with a contract
      release.
- [ ] 2.7 The component workflow runs the checks within its time limit. The code owners file and the
      governed paths in `AGENTS.md` name the new folders, and the code owners file also names
      `tests/omnigate_releases/`.

The judges of the other families are built with the proposals that move them.

## 3. Before the first move

- [ ] 3.1 Get the owner's approval to make `factory-components` a required check on `main`, then make it
      one.
- [ ] 3.2 Show in a trial pull request that a wrong list stops the merge.
