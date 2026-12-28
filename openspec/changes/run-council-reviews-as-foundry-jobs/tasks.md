## 1. Review the proposal

- [ ] 1.1 Review the [requirements](specs/council-review-execution/spec.md) with the Hermes, omniGate, openBot and codeXfactory council owners.
- [ ] 1.2 Compare them with the final `define-foundry-orchestration` text. Confirm that a review job needs no exception to the Foundry's rules.
- [ ] 1.3 Confirm with the council protocol owner that a `governed_broker_job` holder can carry omniGate's proof without a schema change. If it cannot, propose that change first. Confirm too that the normal Hermes installation counts as the operator act that sets up omniGate's identity.
- [ ] 1.4 When a PR exists, generate its sequencing ledger rows with the real PR number and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.5 Record the owner's decision on that exact revision.

## 2. Hand off the build

- [ ] 2.1 Open the adapter change in openXmind. Link it here.
- [ ] 2.2 Open the reviewer profile and signer change in openBot. Require a test that the agent cannot reach the key.
- [ ] 2.3 Open the omniGate change that proves which job holds an assignment. Require a test in which one job presents another's assignment.
- [ ] 2.4 Open the Hermes change that verifies omniGate's proof. Require refusals for altered, late, repeated and missing opinions. Include the trust checks, with a test for each false proof and for an identity the configuration does not name.
- [ ] 2.5 Ask the owner to approve the standing policy, its cap and its end date.

## 3. Try it, then switch

- [ ] 3.1 Replay past reviews on the one test machine. Record agreement, cost and time.
- [ ] 3.2 Run beside the GitHub path. Verify that no trial opinion reaches a decision.
- [ ] 3.3 Rehearse the switch and the way back on a test council.
- [ ] 3.4 Record the owner's decision for each council that moves.
- [ ] 3.5 Propose moving the step that asks for a review off GitHub. Link that change here.
