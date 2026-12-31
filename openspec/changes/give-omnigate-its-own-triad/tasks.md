## 1. Review the proposal

- [x] 1.1 Compare the [modified requirement](specs/factory-component-assembly/spec.md) with the [ratified one](../split-factory-components/specs/factory-component-assembly/spec.md). Confirm that all ratified text and both scenarios are still there.
- [x] 1.2 [Rehearse the Triad locally](review/rehearsal.md) with the pinned generator. Record which checks accept it and which refuse it.
- [x] 1.3 Confirm that the three names are free on GitHub on the day they are created.
- [x] 1.4 When a pull request exists, generate the sequencing ledger row with its real number and inspect the difference. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [x] 1.5 Record the [owner's decision](review/ratification.md) on the exact revision. Create no repository and move no code before then.

## 2. Create omniGate

- [x] 2.1 Get the owner's go-ahead for the three public repositories. Then create them with the pinned generator. Verify a fresh checkout and the generated checks. See the [record](review/ratification.md#creating-the-repositories).
- [x] 2.2 Copy the ring rules from openXfoundry-code, with the source commit and digest of each file. Verify the same 40 families, 90 variants and 144 steps, with zero differences between the two readers.
- [x] 2.3 Publish the ring rule reader as an interface of omniGate-code. Copy the tests of its inner parts from openXfactory. Verify that both copies give the same results.
- [x] 2.4 Publish the minimum list for the ring rules in openXfactory, from the shared examples that exist today. Verify that it has every family and variant, with the digests of its input and expected decision, and that every ring rule case belongs to a group for all releases. See the [list](../../../tests/omnigate_releases/README.md).
- [x] 2.5 Publish the first numbered release with its list of changes, commit, digest, test kit, list of test cases, broken version and result format. Verify that the release record lists the broken version, and that this version fails in the case it names.
- [ ] 2.6 Run the ring rule tests from omniGate-code alone, with no outside connection. Verify that they need no other Foundry repository. Remove one case from the release and its list, then change one expected decision. Verify that the release passes neither time.

## 3. Select it, one parent at a time

- [ ] 3.1 Select omniGate in openXfoundry, with a check of its own imports. Freeze the old copy and compare both copies in its tests. Verify that a missing checkout, a wrong digest, a second selection and a release that fails the newest minimum list are each refused.
- [ ] 3.2 Update openXmuscle's component check and move it to the published ring rule reader in the change that selects the new openXfoundry. Add a check of its own imports. Verify that any other extra component and any import of an inner ring module are refused.
- [ ] 3.3 Hand off the openXfactory work to a Speckit feature. It covers the component check, the move to the published ring rule reader, the removal of the tests that moved, a check of its own imports and the [repository map](../../../docs/architecture/repo-map.md).
- [ ] 3.4 Tell each domain factory that checks the whole chain what its own check must accept. Verify that its current selection still works unchanged.
- [ ] 3.5 Remove the old copy from openXfoundry-code once nothing selected imports it. Move the `managed-attempts` rule from openXfoundry-spec to omniGate-spec in the same step. Verify that no repository has a rule for code it no longer holds, and that reverting the change restores the earlier selection.
- [ ] 3.6 When the minimum list changes, test the selected release against it in openXfoundry. Verify that a failure is published and that a parent's check refuses to newly select that release.

## 4. Settle the rules

- [ ] 4.1 Update the wording about where omniGate is built in both Foundry drafts, or in a follow-up if they are ratified first. In [pull request 1404](https://github.com/opensoft/openXfactory/pull/1404), add the minimum list to the plan for the shared stand-ins, and add the mode to what a permit must contain. Verify that one set of stand-ins is planned, in openXfactory.
- [ ] 4.2 After both drafts are ratified, propose moving the rules that only omniGate follows to omniGate-spec. Verify that each rule has one home.
- [ ] 4.3 Decide where the machine-side program's code lives before the first real combination test.
- [ ] 4.4 Give the omniGate service's own Speckit feature the [three testing rules](specs/factory-component-assembly/spec.md) as an entry condition: standalone tests, the three modes and the minimum list. Verify that its plan covers every scenario of those rules before the first service release, including each mix of real and stand-in parts that must be refused.
- [ ] 4.5 Give the machine side the matching rule. Verify that an enrolled machine refuses a permit from a test mode, a permit with an unknown key and an attempt to give it the keys of a test. Verify that a disposable test machine cannot be enrolled.
- [ ] 4.6 Add the service groups to the minimum list in openXfactory before the first service release. Verify that each case has the digest of its settings and steps, the expected answer, and its starts, input releases and forbidden attempts.
- [ ] 4.7 Confirm that no task here deploys a service, enrolls a machine, selects a runtime or publishes private code.
