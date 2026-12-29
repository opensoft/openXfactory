## 1. Review the proposal

- [x] 1.1 Reviewed the three spec files. Brett Heap ratified both changes they amend and this one. No governed host or enrolled worker has to change. The Foundry draft follows in 2.3.
- [x] 1.2 Compare both modified requirements with the ratified ones again. Confirm that all ratified text and scenarios are still there, apart from the one scenario that now names the exception.
- [x] 1.3 When a PR exists, generate its sequencing ledger rows with the real PR number, inspect the diff and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record. Verify strict validation with the pinned CLI on that revision.
- [x] 1.4 Recorded [Brett Heap's ratification](review/ratification.md) of `7510684ad`.

## 2. Hand off the matching text

- [ ] 2.1 Ask the opsXfactory owner to update `docs/worker-enrollment-broker.md`, and the broker owner to update its `README.md`, so neither says the broker is the only one that can create any registration.
- [ ] 2.2 Update the minting paragraph of `contracts/worker-enrollment/README.md` in the next contract release.
- [ ] 2.3 Ask the Foundry owner to add CI's standing approval to the [Foundry draft](https://github.com/opensoft/openXfactory/pull/1404), which today sends every job through the approval service.

## 3. Hand off the behavior

- [ ] 3.1 omniGate: standing approvals, both checks, permits and the record. Test each refusal in `omninode-ci-admission`.
- [ ] 3.2 Pool service: one-job registrations only, its own unused ones deleted, and the daily comparison. Test that it has no code path for a standing registration, a remove token or a runner group change.
- [ ] 3.3 Record the App's custody, scope, rotation and revocation in the owning factory's credential files before the App is created.
