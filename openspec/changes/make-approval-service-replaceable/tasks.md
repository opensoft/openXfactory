## 1. Review the proposal

- [ ] 1.1 Review the [requirements](specs/approval-service-adapter/spec.md) with the Hermes, openXmind, omniGate and domain factory owners.
- [ ] 1.2 Compare them with the published [runtime contracts](../../../contracts/hermes-runtime/README.md). Confirm that no released file has to change.
- [ ] 1.3 List every caller of Hermes and the operations each one uses. Confirm that the shared operations cover them.
- [ ] 1.4 List every record Hermes keeps. Mark those with no published format.
- [ ] 1.5 When a PR exists, generate its sequencing ledger rows with the real PR number and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.6 Record the owner's decision on that exact revision.

## 2. Build and prove the contract

- [ ] 2.1 Open the change that publishes the shared operations and tests. Link it here.
- [ ] 2.2 Open the Hermes adapter change. Require its current callers to pass unchanged.
- [ ] 2.3 Build the small test service in openXmind. Require it to pass the shared tests without using any Hermes code.
- [ ] 2.4 Open the change that gives Hermes's private records a published format.
- [ ] 2.5 Add the scheduled export and its check. Require a missing record and a planted fake secret to be caught.

## 3. Move callers and rehearse

- [ ] 3.1 Move each caller to the shared operations. Verify that it refuses an old term.
- [ ] 3.2 Rehearse a full change to the test service and back on test data. Stop it once at every step and verify that two services are never active. Withdraw an approval just after the export and verify that the new service honors it.
- [ ] 3.3 Record how long approvals paused.
- [ ] 3.4 Retire direct use of Hermes's API after the last caller moves.
