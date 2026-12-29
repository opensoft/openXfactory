## 1. Review the proposal

- [x] 1.1 Compare the [modified requirement](specs/factory-component-assembly/spec.md) with the [ratified one](../split-factory-components/specs/factory-component-assembly/spec.md). Confirm that all ratified text and both scenarios are still there.
- [x] 1.2 [Rehearse the Triad locally](review/rehearsal.md) with the pinned generator. Record which checks accept it and which refuse it.
- [ ] 1.3 Confirm that the three names are free on GitHub on the day they are created.
- [x] 1.4 When a pull request exists, generate the sequencing ledger row with its real number and inspect the difference. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.5 Record the owner's decision on the exact revision. Create no repository and move no code before then.

## 2. Create omniGate

- [ ] 2.1 Get the owner's go-ahead for the three public repositories. Then create them with the pinned generator. Verify a fresh checkout and the generated checks.
- [ ] 2.2 Copy the ring rules from openXfoundry-code, with the source commit and digest of each file. Verify the same 40 families, 90 variants and 144 steps, with zero differences between the two readers.
- [ ] 2.3 Publish the first numbered release with its list of changes.
- [ ] 2.4 Run the ring rule tests from omniGate-code alone, with no outside connection. Verify that they need no other Foundry repository.

## 3. Select it, one parent at a time

- [ ] 3.1 Select omniGate in openXfoundry. Freeze the old copy and compare both copies in its tests. Verify that a missing checkout, a wrong digest and a second selection are each refused.
- [ ] 3.2 Update openXmuscle's component check and its ring code location in the change that selects the new openXfoundry. Verify that any other extra component is still refused.
- [ ] 3.3 Hand off the openXfactory work to a Speckit feature. It covers the component check, the ring code imports, their tests and the [repository map](../../../docs/architecture/repo-map.md).
- [ ] 3.4 Tell each domain factory that checks the whole chain what its own check must accept. Verify that its current selection still works unchanged.
- [ ] 3.5 Remove the old copy from openXfoundry-code once nothing selected imports it. Verify that reverting the change restores the earlier selection.

## 4. Settle the rules

- [ ] 4.1 Update the wording about where omniGate and the shared stand-ins are built in both Foundry drafts, or in a follow-up if they are ratified first. Verify that one set of stand-ins is planned, not two.
- [ ] 4.2 After both drafts are ratified, propose moving the rules that only omniGate follows to omniGate-spec. Verify that each rule has one home.
- [ ] 4.3 Decide where the machine-side program's code lives before the first real combination test.
- [ ] 4.4 Give the omniGate service's own Speckit feature the [standalone rule](specs/factory-component-assembly/spec.md) as an entry condition. Verify that its plan covers all five scenarios before the first service release.
- [ ] 4.5 Confirm that no task here deploys a service, enrolls a machine, selects a runtime or publishes private code.
