## 1. Review the proposal

- [ ] 1.1 Review the [enrollment requirement](specs/worker-enrollment-broker/spec.md) and the [Rings requirement](specs/omnigate-rings/spec.md) with the enrollment, Rings, omniGate and clearing owners. Confirm that no enrolled host or ring member has to change.
- [ ] 1.2 Review it together with the [temporary host record](../define-foundry-orchestration/design.md#the-temporary-host-record) in the Foundry draft. Verify that the two match before either is accepted.
- [ ] 1.3 Compare both modified requirements with the ratified ones again. Confirm that all ratified text and scenarios are still there.
- [ ] 1.4 When a PR exists, generate its sequencing ledger rows with the real PR number, inspect the diff and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record. Verify strict validation with the pinned CLI on that revision.
- [ ] 1.5 Record the owner's decision on that exact revision. Approve no temporary host record before then.

## 2. Hand off the behavior

- [ ] 2.1 Ask the Enrollment Broker owner to confirm that the broker refuses a temporary host record and records the refusal. Link the evidence here.
- [ ] 2.2 Track the [enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389), which leases a host with no GitHub runner for its rings. Verify that no new record can be approved for a host once the broker can issue it a lease that covers its ring.
- [ ] 2.3 Ask the Rings owner to let the candidate records show a temporary host record in place of a binding, because they refuse a machine without one. Then ask for offline examples for a record in its own ring, a community ring, another worker, a stale selection and a record that has ended. Verify that the existing examples stay unchanged.
- [ ] 2.4 Update the dependency in the [Foundry draft](../define-foundry-orchestration/design.md#dependencies-on-other-decisions) with the decision.
